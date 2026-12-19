from pathlib import Path
import unittest

HTML = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")


class NewsletterCopyTests(unittest.TestCase):
    def test_description_is_neutral(self):
        modal = HTML.split('<dialog id="newsletter-dialog"', 1)[1].split("</dialog>", 1)[0]
        self.assertIn('<p id="newsletter-description">Zapisz się do newslettera Marii Dunkel.</p>', modal)
        self.assertNotIn('newsletter__note', modal)
        self.assertNotIn('Otrzymuj powiadomienia', modal)
        self.assertNotIn('Tylko wtedy', modal)
        self.assertIn('aria-describedby="newsletter-description"', modal)


if __name__ == "__main__":
    unittest.main()
