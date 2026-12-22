# -*- coding: utf-8 -*-
"""v4.9 시작 인사말: 시간대·요일·날씨 문구, 무작위(최근 문구 피함), 기상청 응답 읽기, 팝업 닫기, 실패해도 프로그램은 정상."""
import json
import os
import random
import shutil
import sys
import tempfile
import time
import tkinter as tk
import tkinter.font as tkfont
import unittest
from datetime import datetime, timedelta
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_classifier_v3_7 import load_module  # noqa: E402

m = load_module("clf_v49", os.environ.get("CLF_UI_PATH") or os.path.join(os.path.dirname(HERE), "photo_video_classifier_v4_9_greeting.py"))
RAIN = {"kind": "rain", "temp": 12.0, "text": "비", "pop": 80.0}


def feed(place="서울특별시 중구 명동", tm="202612222300", rows=((1, 1, 2.0, 3, 0, 20, "구름 많음"), (2, 1, -5.0, 1, 0, 0, "맑음"))):
    return f"<rss><item><category>{place}</category><header> <tm>{tm}</tm></header><body>" + "".join(
        f'<data seq="{i}"> <hour>{h}</hour> <day>{d}</day> <temp>{t}</temp> <sky>{s}</sky> <pty>{p}</pty> <wfKor>{w}</wfKor> <pop>{o}</pop> </data>'
        for i, (h, d, t, s, p, o, w) in enumerate(rows)) + "</body></item></rss>"


class TextTests(unittest.TestCase):
    def test_time_slots(self):
        expect = {0: "night", 3: "night", 4: "dawn", 6: "dawn", 7: "morning", 10: "morning", 11: "lunch", 13: "lunch",
                  14: "afternoon", 17: "afternoon", 18: "evening", 21: "evening", 22: "night"}
        for hour, slot in expect.items():
            self.assertEqual(m.greeting_slot(datetime(2026, 12, 23, hour)), slot)

    def test_every_hour_day_and_weather_gives_matching_text(self):
        rng = random.Random(1)
        moods = [None, RAIN, {"kind": "snow", "temp": -1.0}, {"kind": "clear", "temp": 33.0}, {"kind": "clear", "temp": -9.0},
                 {"kind": "clear", "temp": 15.0}, {"kind": "cloudy", "temp": 15.0}, {"kind": "cloudy", "temp": 15.0, "pop": 70.0}]
        for hours in range(24 * 7):
            now = datetime(2026, 12, 21) + timedelta(hours=hours)
            late = 1 if m.greeting_slot(now) in ("evening", "night") else 0
            for weather in moods:
                g = m.compose_greeting(now, weather, [], rng)
                slot, mood = g["slot"], m.weather_mood(weather)
                self.assertIn(g["title"], m.GREETING_TITLES[slot])
                allowed = m.GREETING_BODIES[slot] + m.GREETING_WEEKDAYS[(now - timedelta(hours=4)).weekday()][late]
                self.assertIn(g["body"], allowed + (m.GREETING_WEATHERS[mood][late] if mood else []))

    def test_example_phrases_from_owner_are_included(self):
        self.assertIn("대표님 오늘도 즐겁게 시작하세요^^!", m.GREETING_TITLES["morning"])
        self.assertIn("대표님, 남은 시간도 화이팅하세요!", m.GREETING_TITLES["afternoon"])
        self.assertIn("오늘도 고생 많으셨어요, 대표님~", m.GREETING_TITLES["evening"])
        self.assertIn("빠르게 작업해드릴게요!", m.GREETING_BODIES["evening"])

    def test_weather_mood(self):
        for weather, mood in ((RAIN, "rain"), ({"kind": "clear", "temp": 31}, "hot"), ({"kind": "clear", "temp": -4}, "cold"),
                              ({"kind": "cloudy", "temp": 10, "pop": 60}, "umbrella"), ({"kind": "clear", "temp": 10}, "clear"), (None, ""), ({}, "")):
            self.assertEqual(m.weather_mood(weather), mood)

    def test_random_and_does_not_repeat_soon(self):
        recent, titles, now = [], [], datetime(2026, 12, 23, 9)
        for _ in range(40):
            g = m.compose_greeting(now, RAIN, recent)
            self.assertNotIn(g["title"], recent[-6:])
            self.assertNotIn(g["body"], recent[-6:])
            recent = (recent + [g["title"], g["body"]])[-m.GREETING_REMEMBER:]
            titles.append(g["title"])
        self.assertGreaterEqual(len(set(titles)), 6)


class WeatherTests(unittest.TestCase):
    def test_nearest_hour_is_used(self):
        w = m.parse_weather(feed(), "서울특별시 중구", datetime(2026, 12, 23, 1, 10))
        self.assertEqual((w["kind"], w["temp"], w["text"]), ("cloudy", 2.0, "구름 많음"))
        self.assertEqual(m.parse_weather(feed(), "서울특별시 중구", datetime(2026, 12, 23, 1, 50))["kind"], "clear")

    def test_rain_and_snow(self):
        for pty, kind in ((1, "rain"), (2, "snow"), (3, "snow"), (4, "rain")):
            w = m.parse_weather(feed(rows=[(1, 1, 1.0, 4, pty, 90, "x")]), "서울", datetime(2026, 12, 23, 1))
            self.assertEqual(w["kind"], kind)

    def test_wrong_region_old_or_broken_answers_are_ignored(self):
        now = datetime(2026, 12, 23, 1)
        self.assertIsNone(m.parse_weather(feed("서울특별시 동작구 신대방제2동"), "경기도 수원", now))
        self.assertIsNone(m.parse_weather(feed(), "서울", now + timedelta(days=2)))
        for text in ("", "<html>점검 중</html>", feed(rows=[])):
            self.assertIsNone(m.parse_weather(text, "서울", now))

    def test_no_internet_returns_none(self):
        with mock.patch.dict(os.environ, {"PVC_WEATHER_URL": "http://127.0.0.1:9/{}"}):
            self.assertIsNone(m.fetch_weather("서울"))
        self.assertIsNone(m.fetch_weather("없는 지역"))


class PopupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="v49_")
        patch = mock.patch.dict(os.environ, {"PVC_DATA_DIR": self.tmp, "PVC_DESKTOP_DIR": self.tmp, "PVC_FEEDBACK_URL": "http://127.0.0.1:9/x",
                                             "PVC_WEATHER_URL": "http://127.0.0.1:9/{}"})
        patch.start()
        self.addCleanup(patch.stop)
        self.root = tk.Tk()
        self.app = m.PhotoVideoClassifierApp(self.root)
        self.pump(0.05)

    def tearDown(self):
        self.root.update()
        self.root.destroy()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def pump(self, seconds, until=None):
        end = time.time() + seconds
        while time.time() < end and not (until and until()):
            self.root.update()
            time.sleep(0.01)

    def state(self):
        with open(os.path.join(self.tmp, "greeting.json"), encoding="utf-8") as f:
            return json.load(f)

    def test_opens_with_weather_and_closes(self):
        with mock.patch.object(m, "fetch_weather", lambda region, *a: dict(RAIN)):
            self.app.start_greeting()
            self.pump(3, lambda: self.app.greeting_window)
        self.assertIn("서울 · 비 12°", self.app.greeting_region.cget("text"))
        self.assertEqual(self.state()["weather"]["kind"], "rain")
        self.assertEqual(len(self.state()["recent"]), 2)
        self.app.close_greeting()
        self.assertIsNone(self.app.greeting_window)
        self.app.close_greeting()  # 두 번 닫아도 괜찮음

    def test_slow_or_missing_weather_still_greets_quickly(self):
        with mock.patch.object(m, "fetch_weather", lambda region, *a: time.sleep(4)):
            start = time.time()
            self.app.start_greeting()
            self.pump(3, lambda: self.app.greeting_window)
        self.assertIsNotNone(self.app.greeting_window)
        self.assertLess(time.time() - start, 2.5)
        self.assertIn("날씨 지역: 서울", self.app.greeting_region.cget("text"))

    def test_region_choice_is_remembered(self):
        asked = []
        with mock.patch.object(m, "fetch_weather", lambda region, *a: asked.append(region) or dict(RAIN)):
            self.app.start_greeting()
            self.pump(3, lambda: self.app.greeting_window)
            self.app.set_weather_region("부산")
            self.pump(3, lambda: "부산 · 비" in self.app.greeting_region.cget("text"))
        self.assertIn("부산 · 비", self.app.greeting_region.cget("text"))
        self.assertEqual(asked, ["서울", "부산"])
        self.assertEqual(self.state()["region"], "부산")

    def test_closing_while_region_loads_does_not_reopen(self):
        with mock.patch.object(m, "fetch_weather", lambda region, *a: time.sleep(0.3) or dict(RAIN)):
            self.app._open_greeting(m.compose_greeting(datetime.now()), None)
            self.app.set_weather_region("제주")
            self.app.close_greeting()
            self.pump(0.8)
        self.assertIsNone(self.app.greeting_window)

    def test_broken_state_file_does_not_stop_program(self):
        for content in ("{깨진", "[1]", '{"recent": 5, "weather": 3, "region": 7}'):
            with open(os.path.join(self.tmp, "greeting.json"), "w", encoding="utf-8") as f:
                f.write(content)
            self.app.start_greeting()
            self.pump(1.8, lambda: self.app.greeting_window)
            self.app.close_greeting()
        self.app.selected_folders = [self.tmp]
        self.app.show("ready")
        self.root.update()

    def test_popup_fits_inside_main_window_and_all_texts_fit(self):
        bodies = [t for v in m.GREETING_BODIES.values() for t in v]
        bodies += [t for d in (m.GREETING_WEEKDAYS, m.GREETING_WEATHERS) for pair in d.values() for part in pair for t in part]
        for texts, size, bold, width in (([t for v in m.GREETING_TITLES.values() for t in v], 13, True, 300), (bodies, 10, False, 290)):
            font = tkfont.Font(root=self.root, family=m.UI_FONT, size=size, weight="bold" if bold else "normal")
            for text in texts:
                lines = m.balance_lines(self.root, text, size, bold, width).split("\n")
                self.assertLessEqual(len(lines), 2, text)
                self.assertLessEqual(max(font.measure(x) for x in lines), width, text)
        for theme in ("white", "black"):
            self.app.theme_var.set(theme)
            for icon in ("sun", "cloud", "rain", "snow", "moon"):
                self.app._open_greeting({"title": "인사", "body": "문구", "icon": icon}, RAIN)
                self.root.update()
                self.assertLessEqual(self.app.greeting_window.winfo_width(), self.root.winfo_width())


if __name__ == "__main__":
    unittest.main()
