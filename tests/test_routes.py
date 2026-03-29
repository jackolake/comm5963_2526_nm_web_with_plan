import unittest

from app import app


class RouteSmokeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_public_pages_return_ok(self):
        for path in ['/', '/program', '/faculty', '/admissions', '/student-life', '/contact']:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn('<!doctype html>', response.get_data(as_text=True).lower())

    def test_program_page_shows_recommended_elective(self):
        response = self.client.get('/program')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('COMM 5963', html)
        self.assertIn('New Media &amp; Computing', html)

    def test_faculty_page_shows_original_roster_names(self):
        response = self.client.get('/faculty')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('Prof. Hsuan-ting CHEN', html)
        self.assertIn('Prof. YANG Tian', html)
        self.assertIn('Mr. JI Jingtao', html)
        self.assertIn('Ms. WONG Elina', html)


if __name__ == '__main__':
    unittest.main()

