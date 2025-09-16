import tempfile
import unittest
from pathlib import Path

from spark_ai.webapps import get_free_music_portal_html, write_free_music_portal_html


class TestFreeMusicPortal(unittest.TestCase):

    def test_html_contains_expected_sections(self):
        html = get_free_music_portal_html()

        self.assertIn('<title>🎵 Musica Gratis per Te</title>', html)
        self.assertIn("downloadMusic('rock')", html)
        self.assertIn("window.open(sites[type], '_blank');", html)

    def test_write_html_to_directory(self):
        html = get_free_music_portal_html()

        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = write_free_music_portal_html(tmpdir)

            self.assertTrue(Path(output_path).is_file())
            self.assertEqual(Path(output_path).read_text(encoding='utf-8'), html)

    def test_write_html_to_file_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / 'portal.html'

            output_path = write_free_music_portal_html(file_path)

            self.assertEqual(output_path, file_path)
            self.assertEqual(file_path.read_text(encoding='utf-8'), get_free_music_portal_html())
