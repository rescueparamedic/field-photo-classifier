# -*- coding: utf-8 -*-
"""v4.3 개선 요청 테스트: 가짜 '구글' 서버로 보내기, 인터넷 없을 때 보관 후 다시 보내기, 관리자 버튼."""
import http.server
import json
import os
import shutil
import sys
import tempfile
import threading
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

import tkinter as tk  # noqa: E402

m = load_module("clf_v43", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_3_feedback.py"))


class FakeAppsScript:
    def __init__(self):
        self.received = []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
                outer.received.append(json.loads(body.decode("utf-8")))
                out = json.dumps({"ok": True, "message": "saved"}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(out)))
                self.end_headers()
                self.wfile.write(out)

            def log_message(self, *a):
                pass
        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}/exec"

    def stop(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v43_")
        self.server = FakeAppsScript()
        self.old_env = {k: os.environ.get(k) for k in ("PVC_DATA_DIR", "PVC_FEEDBACK_URL")}
        os.environ["PVC_DATA_DIR"] = self.tmp
        os.environ["PVC_FEEDBACK_URL"] = self.server.url
        self.orig = {k: getattr(m, k) for k in ("load_settings", "save_settings", "ADMIN_SHEET_URL")}
        m.load_settings = lambda: {}
        m.save_settings = lambda s: None
        self.root = tk.Tk()
        self.root.withdraw()
        self.app = m.PhotoVideoClassifierApp(self.root)

    def tearDown(self):
        self.root.update()
        self.root.destroy()
        self.server.stop()
        for k, v in self.orig.items():
            setattr(m, k, v)
        for k, v in self.old_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write_and_send(self, text, name=""):
        self.app.open_feedback()
        self.assertEqual(self.app.view, "feedback")
        self.app.feedback_text.insert("1.0", text)
        self.app.feedback_name_var.set(name)
        self.app.submit_feedback()
        end = time.time() + 20
        while self.app.view != "done" and time.time() < end:
            self.root.update()
            time.sleep(0.02)
        self.assertEqual(self.app.view, "done")

    def test_first_screen_has_feedback_link_and_no_admin_link(self):
        self.assertEqual(self.app.feedback_link.cget("text"), "개선 요청")
        self.assertFalse(hasattr(self.app, "admin_link"))

    def test_send_reaches_sheet_with_only_text_fields(self):
        self.write_and_send("영상도 날짜별로 나눠 주세요", "김반장")
        self.assertEqual(self.app.done_info["title"], "보냈어요")
        got = self.server.received[0]
        self.assertEqual((got["text"], got["name"], got["version"], got["app"]), ("영상도 날짜별로 나눠 주세요", "김반장", m.APP_VERSION, "FieldPhotoClassifier"))
        self.assertEqual(set(got), {"app", "text", "name", "version", "client_id", "sent_at"}, "사진·경로 등 다른 정보는 보내지 않음")
        self.assertEqual(m.feedback_profile()["name"], "김반장", "이름은 다음에도 채워 둠")

    def test_offline_keeps_then_resends(self):
        os.environ["PVC_FEEDBACK_URL"] = "http://127.0.0.1:9/exec"
        self.write_and_send("인터넷 없을 때 쓴 요청")
        self.assertEqual(self.app.done_info["title"], "보관해 두었어요")
        self.assertEqual(len(m.load_outbox()), 1)
        os.environ["PVC_FEEDBACK_URL"] = self.server.url
        self.assertEqual(m.flush_outbox(), 1)
        self.assertEqual(self.server.received[-1]["text"], "인터넷 없을 때 쓴 요청")
        self.assertFalse(os.path.exists(m._outbox_path()))

    def test_empty_text_is_not_sent(self):
        orig = m.messagebox.showinfo
        m.messagebox.showinfo = lambda *a, **k: None
        try:
            self.app.open_feedback()
            self.app.submit_feedback()
        finally:
            m.messagebox.showinfo = orig
        self.assertEqual(self.app.view, "feedback")
        self.assertEqual(self.server.received, [])

    def test_long_text_is_cut(self):
        item = m.make_feedback("가" * 5000)
        self.assertEqual(len(item["text"]), m.FEEDBACK_MAX)

    def test_client_id_is_stable(self):
        self.assertEqual(m.feedback_profile()["client_id"], m.feedback_profile()["client_id"])

    def test_admin_link_only_on_admin_pc(self):
        m.ADMIN_SHEET_URL = "https://docs.google.com/spreadsheets/d/example"
        self.app.show("empty")
        self.assertFalse(hasattr(self.app, "admin_link"))
        m.save_feedback_profile(admin=True)
        self.app.show("empty")
        self.assertEqual(self.app.admin_link.cget("text"), "요청 모아보기")


if __name__ == "__main__":
    unittest.main()
