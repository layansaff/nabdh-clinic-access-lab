import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class AppSmokeTests(unittest.TestCase):
    def test_bilingual_app_renders_without_exception(self):
        app_path = Path(__file__).resolve().parent.parent / "app.py"
        app = AppTest.from_file(str(app_path), default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.tabs), 4)
        planning_days = next(slider for slider in app.get("slider") if slider.label == "Days in planning window")
        self.assertEqual(planning_days.value, 30)
        self.assertEqual(
            {button.label for button in app.get("download_button")},
            {"Download pilot measurement plan (CSV)", "Export decision frontier (CSV)"},
        )
        app.session_state["lang"] = "ar"
        app.run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.tabs), 4)
        self.assertEqual(
            {button.label for button in app.get("download_button")},
            {"تنزيل خطة قياس التجربة (CSV)", "تنزيل بيانات حدّ القرار (CSV)"},
        )


if __name__ == "__main__":
    unittest.main()
