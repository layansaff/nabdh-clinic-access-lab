import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class AppSmokeTests(unittest.TestCase):
    def test_bilingual_app_renders_without_exception(self):
        app_path = Path(__file__).resolve().parent.parent / "app.py"
        app = AppTest.from_file(str(app_path), default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.tabs), 4)
        self.assertEqual(app.get("slider")[0].value, 30)
        self.assertEqual(len(app.get("download_button")), 1)
        self.assertEqual(app.get("download_button")[0].label, "Download pilot measurement plan (CSV)")
        app.session_state["lang"] = "ar"
        app.run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.tabs), 4)
        self.assertEqual(len(app.get("download_button")), 1)


if __name__ == "__main__":
    unittest.main()
