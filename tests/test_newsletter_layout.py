from pathlib import Path
import unittest

HTML = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")
CSS = (Path(__file__).resolve().parents[1] / "assets/css/style.css").read_text(encoding="utf-8")


class NewsletterLayoutTests(unittest.TestCase):
    def test_dialog_controls(self):
        modal = HTML.split('<dialog id="newsletter-dialog"', 1)[1].split("</dialog>", 1)[0]
        self.assertIn('aria-labelledby="newsletter-title"', modal)
        self.assertIn('Nie przegap kolejnej historii</h2>', modal)
        self.assertNotIn('newsletter__note', modal)
        self.assertNotIn('newsletter__fallback', modal)
        self.assertIn('<button type="button" class="newsletter__close">Zamknij</button>', modal)
        self.assertLess(modal.index('</iframe>'), modal.index('class="newsletter__close"'))
        self.assertIn('id="newsletter-link" href="https://mariadunkel.substack.com/subscribe"', HTML)

    def test_dialog_style(self):
        dialog = CSS.split('.newsletter {', 1)[1].split('}', 1)[0]
        heading = CSS.split('.newsletter h2 {', 1)[1].split('}', 1)[0]
        self.assertIn('border: 0;', dialog)
        self.assertIn('box-shadow:', dialog)
        self.assertIn('"Source Serif 4"', heading)
        self.assertIn('text-align: center;', heading)
        close = CSS.split('.newsletter__close {', 1)[1].split('}', 1)[0]
        self.assertIn('min-height: 44px;', close)
        self.assertNotIn('position: absolute', close)


if __name__ == "__main__":
    unittest.main()
