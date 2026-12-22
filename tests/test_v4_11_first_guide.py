# -*- coding: utf-8 -*-
"""v4.11 설치하고 처음 켤 때만 사용방법 창이 저절로 뜸. main()을 그대로 실행해 확인."""
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v411", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_11_first_guide.py"))


class FirstGuideTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v411_")
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        patch = mock.patch.dict(os.environ, {"PVC_DATA_DIR": self.tmp, "PVC_DESKTOP_DIR": self.tmp, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x",
                                             "PVC_WEATHER_URL": "http://127.0.0.1:9/{}"})
        patch.start()
        self.addCleanup(patch.stop)

    def start(self, wait=4.0):
        """프로그램을 켰다가 끔 → 저절로 뜬 창 이름."""
        seen = []

        class App(m.PhotoVideoClassifierApp):
            def __init__(self, root):
                super().__init__(root)
                end = time.time() + wait

                def watch():
                    if self.guide_window is not None:
                        seen.append("guide")
                    elif self.greeting_window is not None:
                        seen.append("greeting")
                    if seen or time.time() > end:
                        root.after(50, root.destroy) if seen else root.destroy()  # 안 떴으면 뜨기 전에 바로 끔
                    else:
                        root.after(20, watch)
                root.after(20, watch)

        with mock.patch.object(m, "PhotoVideoClassifierApp", App):
            m.main()
        return seen[0] if seen else None

    def put(self, name, text="{}"):
        with open(os.path.join(self.tmp, name), "w", encoding="utf-8") as f:
            f.write(text)

    def test_first_start_shows_guide_then_only_greeting(self):
        self.assertEqual([self.start(), self.start(), self.start()], ["guide", "greeting", "greeting"])

    def test_closed_before_guide_appeared_shows_it_next_time(self):
        self.assertIsNone(self.start(wait=0.0))
        self.assertEqual(self.start(), "guide")
        self.assertEqual(self.start(), "greeting")

    def test_existing_users_are_not_interrupted(self):
        for name in (m.GREETING_FILE, m.FEEDBACK_PROFILE_FILE, m.HISTORY_FILE, m.SETTINGS_FILE):
            self.put(name, "[]" if name == m.HISTORY_FILE else "{}")
            self.assertFalse(m.needs_first_guide(), name)
            self.assertFalse(m.needs_first_guide(), name)
            os.remove(os.path.join(self.tmp, name))
            if os.path.exists(os.path.join(self.tmp, m.GREETING_FILE)):
                os.remove(os.path.join(self.tmp, m.GREETING_FILE))

    def test_broken_file_and_installer_files_are_handled(self):
        self.put(m.GREETING_FILE, "{깨진")
        self.assertFalse(m.needs_first_guide())
        os.remove(os.path.join(self.tmp, m.GREETING_FILE))
        self.put("update_log.txt", "설치")  # 설치 프로그램이 먼저 만드는 파일은 '쓰던 PC'가 아님
        os.makedirs(os.path.join(self.tmp, "app"))
        self.assertTrue(m.needs_first_guide())

    def test_region_and_history_kept_with_flag(self):
        self.put(m.GREETING_FILE, json.dumps({"region": "부산", "recent": ["a"]}))
        self.assertFalse(m.needs_first_guide())
        state = m.load_greeting_state()
        self.assertEqual((state["region"], state["recent"], state["guide_shown"]), ("부산", ["a"], True))


if __name__ == "__main__":
    unittest.main()
