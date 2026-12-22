# -*- coding: utf-8 -*-
"""자동 업데이트 실행기 테스트: 이 PC 안의 가짜 업데이트 서버로 새 버전 받기·확인·되돌림을 검사."""
import functools
import hashlib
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
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import updater_launcher as up  # noqa: E402
import make_release  # noqa: E402


def code(version, body="RESULT.append(VERSION)"):
    return f'VERSION = "{version}"\nRESULT = __import__("builtins").__dict__.setdefault("_pvc_result", [])\n{body}\n'.encode()


def publish(folder, version, data, min_launcher=1, sha=None):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "classifier.py"), "wb") as fh:
        fh.write(data)
    with open(os.path.join(folder, "version.json"), "w", encoding="utf-8") as fh:
        json.dump({"version": version, "file": "classifier.py", "sha256": sha or hashlib.sha256(data).hexdigest(),
                   "min_launcher": min_launcher}, fh)


class Server:
    def __init__(self, folder):
        self.requests = []
        outer = self

        class Handler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a):
                outer.requests.append(self.path)
        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=folder))
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}/version.json"

    def stop(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class UpdaterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="upd_")
        self.web = os.path.join(self.tmp, "web")
        self.bundle = os.path.join(self.tmp, "bundle", "release")
        publish(self.bundle, "4.2", code("4.2"))
        self.server = Server(self.web) if os.makedirs(self.web) is None else None
        self.env = {"PVC_DATA_DIR": os.path.join(self.tmp, "data"), "PVC_BUNDLED_DIR": self.bundle, "PVC_UPDATE_URL": self.server.url}
        self.old_env = {k: os.environ.get(k) for k in self.env}
        os.environ.update(self.env)
        self.cwd = os.getcwd()
        __import__("builtins").__dict__["_pvc_result"] = []

    def tearDown(self):
        os.chdir(self.cwd)
        self.server.stop()
        for k, v in self.old_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def ran(self):
        return __import__("builtins").__dict__["_pvc_result"]

    def test_first_run_installs_bundled_version_offline(self):
        os.environ["PVC_UPDATE_URL"] = "http://127.0.0.1:9/none.json"  # 인터넷 없음
        start = time.time()
        up.main()
        self.assertLess(time.time() - start, 6)
        self.assertEqual(up.installed_info()["version"], "4.2")
        self.assertEqual(self.ran(), ["4.2"])

    def test_newer_version_is_downloaded_and_run(self):
        up.ensure_bundled()
        publish(self.web, "4.3", code("4.3"))
        up.main()
        self.assertEqual(self.ran(), ["4.3"])
        info = up.installed_info()
        self.assertEqual((info["version"], info["prev_version"]), ("4.3", "4.2"))
        self.assertTrue(os.path.isfile(up.app_path(up.PREV_FILE)))

    def test_same_version_does_not_download(self):
        up.ensure_bundled()
        publish(self.web, "4.2", code("4.2"))
        self.assertEqual(up.check_for_update(), "latest")
        self.assertNotIn("/classifier.py", self.server.requests)

    def test_wrong_checksum_is_rejected(self):
        up.ensure_bundled()
        publish(self.web, "4.3", code("4.3"), sha="0" * 64)
        self.assertEqual(up.check_for_update(), "bad_file")
        self.assertEqual(up.installed_info()["version"], "4.2")

    def test_syntax_error_is_rejected(self):
        up.ensure_bundled()
        publish(self.web, "4.3", b"def broken(:\n")
        self.assertEqual(up.check_for_update(), "bad_file")

    def test_needs_new_installer(self):
        up.ensure_bundled()
        publish(self.web, "5.0", code("5.0"), min_launcher=up.LAUNCHER_VERSION + 1)
        self.assertEqual(up.check_for_update(), "need_installer")
        self.assertEqual(up.installed_info()["version"], "4.2")

    def test_broken_new_version_rolls_back_and_is_skipped(self):
        up.ensure_bundled()
        publish(self.web, "4.3", code("4.3", 'raise RuntimeError("시작 오류")'))
        shown = []
        up.show_message = lambda *a, **k: shown.append(a[0])
        up.main()
        self.assertEqual(self.ran(), ["4.2"], "이전 버전으로 실행돼야 함")
        info = up.installed_info()
        self.assertEqual(info["version"], "4.2")
        self.assertIn("4.3", info["skip_versions"])
        self.assertEqual(shown, ["이전 버전으로 실행"])
        self.assertEqual(up.check_for_update(), "skipped", "문제 버전은 다시 받지 않음")

    def test_bundled_newer_than_installed_replaces(self):
        up.ensure_bundled()
        publish(self.bundle, "4.4", code("4.4"))
        up.ensure_bundled()
        self.assertEqual(up.installed_info()["version"], "4.4")

    def test_new_installer_refreshes_icon_even_if_version_is_same(self):
        publish(self.web, "4.2", code("4.2"))
        icon = os.path.join(self.tmp, "data", "assets", "app_icon.ico")
        src = os.path.join(self.tmp, "bundle", "assets")
        os.makedirs(src)
        for content in (b"old", b"new"):
            with open(os.path.join(src, "app_icon.ico"), "wb") as fh:
                fh.write(content)
            up.main()
            with open(icon, "rb") as fh:
                self.assertEqual(fh.read(), content)

    def test_make_release_from_newest_program(self):
        out = os.path.join(self.tmp, "rel")
        meta = make_release.make_release("시험", 1, ROOT, out)
        with open(os.path.join(out, "classifier.py"), "rb") as fh:
            self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), meta["sha256"])
        major, minor = make_release.PATTERN.match(meta["source"]).groups()[:2]
        self.assertEqual(up.version_tuple(meta["version"]), up.version_tuple(f"{major}.{minor}"), "파일 이름 버전과 APP_VERSION이 같아야 함")

    def test_version_compare(self):
        self.assertGreater(up.version_tuple("4.10"), up.version_tuple("4.9"))
        self.assertEqual(up.version_tuple("v4.2"), up.version_tuple("4.2.0"))


if __name__ == "__main__":
    unittest.main()
