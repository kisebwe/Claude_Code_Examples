import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from app import app

class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Course Explainer', response.data)

    def test_index_has_no_raw_css_or_placeholders(self):
        response = self.app.get('/')
        self.assertNotIn(b'...existing code...', response.data)
        self.assertNotIn(b'/* reset basics */', response.data)

    def test_course(self):
        response = self.app.get('/course/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Course Details', response.data)

    def test_course_shows_details(self):
        response = self.app.get('/course/2')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Web Development with Flask', response.data)
        self.assertIn(b'Jane Smith', response.data)
        self.assertIn(b'Routing', response.data)

    def test_index_lists_course_titles(self):
        response = self.app.get('/')
        for i, title in enumerate([b'Introduction to Python', b'Web Development with Flask',
                                   b'Data Science Fundamentals', b'Go Programming Essentials'], 1):
            self.assertIn(title, response.data)
            self.assertIn(f'href="/course/{i}"'.encode(), response.data)
        self.assertNotIn(b'Course 1<', response.data)

    def test_go_course_detail(self):
        response = self.app.get('/course/4')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Go Programming Essentials', response.data)
        self.assertIn(b'Goroutines', response.data)

    def test_course_not_found(self):
        for path in ('/course/0', '/course/99', '/course/abc'):
            self.assertEqual(self.app.get(path).status_code, 404, path)

if __name__ == '__main__':
    unittest.main()