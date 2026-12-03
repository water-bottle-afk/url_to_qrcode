import os
import tempfile
import unittest
from PIL import Image
from qr_generator import is_valid_url, generate_qr_code


class TestQRGenerator(unittest.TestCase):

    def test_valid_urls(self):
        self.assertTrue(is_valid_url("https://github.com"))
        self.assertTrue(is_valid_url("http://example.com/path?query=1"))

    def test_invalid_urls(self):
        self.assertFalse(is_valid_url("not-a-url"))
        self.assertFalse(is_valid_url("ftp://files.example.com"))
        self.assertFalse(is_valid_url("https://"))

    def test_generate_qr_code_creates_valid_png(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            output_file = os.path.join(tmp_dir, "nested", "test_qr.png")
            saved_path = generate_qr_code(output_file, "https://www.python.org")

            self.assertTrue(os.path.exists(saved_path))
            with Image.open(saved_path) as img:
                self.assertEqual(img.format, "PNG")
                self.assertGreater(img.width, 0)

    def test_generate_qr_code_raises_on_bad_url(self):
        with self.assertRaises(ValueError):
            generate_qr_code("should_not_exist.png", "invalid_url")


if __name__ == "__main__":
    unittest.main()
