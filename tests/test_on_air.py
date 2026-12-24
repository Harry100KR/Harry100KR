import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
import on_air  # noqa: E402

START = dt.date(2026, 1, 1)


def payload(counts):
    days = [{"date": str(START + dt.timedelta(i)), "contributionCount": c} for i, c in enumerate(counts)]
    weeks = [{"contributionDays": days[i:i + 7]} for i in range(0, len(days), 7)]
    return {"data": {"user": {"contributionsCollection": {"contributionCalendar": {"weeks": weeks}}}}}


class OnAirTest(unittest.TestCase):
    def test_window_keeps_only_the_latest_days(self):
        days = on_air.window(on_air.parse_days(payload([99] * 5 + list(range(1, 31)))))
        self.assertEqual([c for _, c in days], list(range(1, 31)))

    def test_short_or_silent_window_is_refused(self):
        for counts in ([5] * 29, [7] + [0] * 30):
            with self.assertRaises(ValueError):
                on_air.window(on_air.parse_days(payload(counts)))

    def test_api_error_is_refused(self):
        for bad in ({"errors": [{"message": "x"}]}, {"data": {"user": None}}, {}):
            with self.assertRaises(ValueError):
                on_air.parse_days(bad)

    def test_bar_height(self):
        self.assertEqual(on_air.bar_height(0, 40), 0)
        self.assertEqual(on_air.bar_height(40, 40), on_air.WAVE_MAX / 2)
        self.assertEqual(on_air.bar_height(20, 40), round(on_air.WAVE_MAX / 4))
        self.assertEqual(on_air.bar_height(1, 1000), 2)

    def test_both_themes_are_valid_svg_that_stays_inside_the_card(self):
        for counts in ([1] * 30, [250] * 30, [0] * 29 + [1]):
            days = on_air.window(on_air.parse_days(payload(counts)))
            for theme in on_air.THEMES:
                root = ET.fromstring(on_air.render(days, theme))
                self.assertIn(f"{sum(counts)} contributions", root[0].text)
                for r in root.iter("{http://www.w3.org/2000/svg}rect"):
                    x, y, w, h = (int(r.get(k)) for k in ("x", "y", "width", "height"))
                    self.assertTrue(0 <= x and x + w <= on_air.WIDTH and 0 <= y and y + h <= on_air.HEIGHT)

    def test_every_month_label_can_be_drawn(self):
        for month in range(1, 13):
            on_air.draw_text(on_air.label(dt.date(2026, month, 28)), 0, 0, "#000")

    def test_a_bad_answer_leaves_the_card_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = pathlib.Path(folder)
            card, source = folder / "on-air-dark.svg", folder / "in.json"
            card.write_text("old")
            source.write_text(json.dumps(payload([0] * 30)))
            self.assertEqual(on_air.main(["--input", str(source), "--out", str(folder)]), 1)
            self.assertEqual(card.read_text(), "old")


if __name__ == "__main__":
    unittest.main()
