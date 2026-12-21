# -*- coding: utf-8 -*-
"""S1 안전성 테스트: 복사 기본, 설정 위치, 중간 종료 기록, 원상복구 보호."""
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import m, snapshot, write_bytes, load_module, V36_PATH  # noqa: E402


def build_site(root, n_photos=40, n_videos=3):
    for i in range(1, n_photos + 1):
        write_bytes(os.path.join(root, f"IMG_{i:04d}.jpg"), f"photo-{i}".encode() * 50)
    for i in range(1, n_videos + 1):
        write_bytes(os.path.join(root, f"VID_{i:04d}.mp4"), f"video-{i}".encode() * 50)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="s1_")
        self.site = os.path.join(self.tmp, "현장 A")
        build_site(self.site)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def opts(self, **kw):
        base = dict(folder_count=10, copy_mode=False, separate_video=True)
        base.update(kw)
        return m.ClassificationOptions(**base)


class DefaultsAndSettings(Base):
    def test_copy_is_default_when_nothing_saved(self):
        self.assertEqual(m.normalize_default_settings({})["mode"], "copy")
        self.assertEqual(m.normalize_default_settings({"mode": "bogus"})["mode"], "copy")

    def test_saved_move_is_respected(self):
        self.assertEqual(m.normalize_default_settings({"mode": "move"})["mode"], "move")

    def test_settings_saved_next_to_program_and_legacy_file_read(self):
        with mock.patch.object(m, "app_base_dir", return_value=self.tmp):
            old_cwd = os.getcwd()
            legacy_dir = os.path.join(self.tmp, "cwd")
            os.makedirs(legacy_dir)
            os.chdir(legacy_dir)
            try:
                with open(m.SETTINGS_FILE, "w", encoding="utf-8") as f:
                    json.dump({"folder_count": 17}, f)
                self.assertEqual(m.load_settings()["folder_count"], 17)  # 예전 위치 읽기
                m.save_settings({"folder_count": 22})
                self.assertTrue(os.path.exists(os.path.join(self.tmp, m.SETTINGS_FILE)))
                self.assertEqual(m.load_settings()["folder_count"], 22)  # 새 위치 우선
                self.assertFalse(os.path.exists(os.path.join(self.tmp, m.SETTINGS_FILE + ".tmp")))
            finally:
                os.chdir(old_cwd)


class JournalAndCrash(Base):
    def test_normal_run_leaves_no_journal(self):
        res = m.classify_photo_video_files_engine(self.site, self.opts())
        self.assertTrue(res.manifest_path)
        self.assertEqual(m.find_unfinished_journals(self.site), [])
        self.assertFalse(any(n.endswith(".tmp") for n in os.listdir(self.site)))
        with open(res.manifest_path, encoding="utf-8") as f:
            item = json.load(f)["items"][0]
        self.assertIn("size", item)
        self.assertIn("mtime_ns", item)

    def test_crash_midway_can_be_fully_restored_from_journal(self):
        before = snapshot(self.site)
        real_move = shutil.move
        calls = {"n": 0}

        def crashing_move(src, dst, *a, **k):
            calls["n"] += 1
            if calls["n"] == 15:
                raise KeyboardInterrupt("simulated power loss")
            return real_move(src, dst, *a, **k)

        with mock.patch.object(m.shutil, "move", side_effect=crashing_move):
            with self.assertRaises(KeyboardInterrupt):
                m.classify_photo_video_files_engine(self.site, self.opts())
        journals = m.find_unfinished_journals(self.site)
        self.assertEqual(len(journals), 1)
        self.assertFalse([n for n in os.listdir(self.site) if n.startswith(m.MANIFEST_PREFIX)])
        # 끊긴 폴더는 다시 분류하지 않음 (파일 변경 없음)
        state = snapshot(self.site)
        with self.assertRaises(ValueError):
            m.classify_photo_video_files_engine(self.site, self.opts())
        self.assertEqual(snapshot(self.site), state)
        # 작업 기록으로 원상복구 → 원본과 완전히 같음
        result = m.restore_photo_video_classification_engine(journals[0])
        self.assertEqual(result["restored_count"], 14)
        self.assertEqual(result["error_count"], 0)
        after = {k: v for k, v in snapshot(self.site).items() if not k.endswith(".restored")}
        self.assertEqual(after, before)
        self.assertEqual(m.find_unfinished_journals(self.site), [])
        self.assertEqual([d for d in os.listdir(self.site) if os.path.isdir(os.path.join(self.site, d))], [])
        # 복구 후에는 다시 분류 가능
        res = m.classify_photo_video_files_engine(self.site, self.opts())
        self.assertEqual(res.photo_count, 40)

    def test_crash_during_copy_restores_without_touching_originals(self):
        before = snapshot(self.site)
        real_copy = shutil.copy2
        calls = {"n": 0}

        def crashing_copy(src, dst, *a, **k):
            calls["n"] += 1
            if calls["n"] == 7:
                raise KeyboardInterrupt()
            return real_copy(src, dst, *a, **k)

        with mock.patch.object(m.shutil, "copy2", side_effect=crashing_copy):
            with self.assertRaises(KeyboardInterrupt):
                m.classify_photo_video_files_engine(self.site, self.opts(copy_mode=True))
        journal = m.find_unfinished_journals(self.site)[0]
        result = m.restore_photo_video_classification_engine(journal)
        self.assertEqual(result["deleted_count"], 6)
        after = {k: v for k, v in snapshot(self.site).items() if not k.endswith(".restored")}
        self.assertEqual(after, before)


class RestoreProtection(Base):
    def test_edited_copy_result_is_kept(self):
        res = m.classify_photo_video_files_engine(self.site, self.opts(copy_mode=True))
        edited = os.path.join(self.site, "사진_01", "IMG_0001.jpg")
        with open(edited, "ab") as f:
            f.write(b"user edit")
        result = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual(result["protected_count"], 1)
        self.assertTrue(os.path.exists(edited))
        self.assertEqual(result["deleted_count"], 42)

    def test_copy_without_original_is_kept(self):
        res = m.classify_photo_video_files_engine(self.site, self.opts(copy_mode=True))
        os.remove(os.path.join(self.site, "IMG_0002.jpg"))
        result = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual(result["protected_count"], 1)
        self.assertTrue(os.path.exists(os.path.join(self.site, "사진_02", "IMG_0002.jpg")))

    def test_tampered_manifest_cannot_delete_outside_site(self):
        res = m.classify_photo_video_files_engine(self.site, self.opts(copy_mode=True))
        outside_dir = os.path.join(self.tmp, "다른 폴더")
        outside = os.path.join(outside_dir, "중요.jpg")
        write_bytes(outside, b"precious")
        with open(res.manifest_path, encoding="utf-8") as f:
            payload = json.load(f)
        payload["items"].append({"source": outside, "target": outside, "type": "photo", "mode": "copy"})
        payload["items"].append({"source": os.path.join(self.site, "IMG_0003.jpg"), "target": outside, "type": "photo", "mode": "move"})
        payload["created_dirs"].append(outside_dir)
        with open(res.manifest_path, "w", encoding="utf-8") as f:
            json.dump(payload, f)
        result = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertTrue(os.path.exists(outside))
        self.assertGreaterEqual(result["protected_count"], 2)

    def test_move_mode_restore_still_complete(self):
        before = snapshot(self.site)
        res = m.classify_photo_video_files_engine(self.site, self.opts())
        res = m.mark_classification_result_completed(res)
        result = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual((result["restored_count"], result["protected_count"], result["error_count"]), (43, 0, 0))
        self.assertEqual(snapshot(self.site), before)

    @unittest.skipUnless(V36_PATH and os.path.exists(V36_PATH), "V36_PATH 미지정")
    def test_v36_manifest_still_restorable(self):
        v36 = load_module("clf_v36_s1", V36_PATH)
        before = snapshot(self.site)
        res = v36.classify_photo_video_files_engine(self.site, v36.ClassificationOptions(folder_count=10, copy_mode=True))
        res = v36.mark_classification_result_completed(res)
        result = m.restore_photo_video_classification_engine(res.manifest_path)
        self.assertEqual((result["deleted_count"], result["protected_count"], result["error_count"]), (43, 0, 0))
        self.assertEqual(snapshot(self.site), before)


if __name__ == "__main__":
    unittest.main()
