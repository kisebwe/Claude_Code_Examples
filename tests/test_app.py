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

    def test_contact_page(self):
        response = self.app.get('/contact')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Contact Us', response.data)
        self.assertIn(b'Course Explainer Team', response.data)
        self.assertIn(b'href="mailto:info@example.com"', response.data)
        self.assertIn(b'123 Learning Street', response.data)
        self.assertIn(b'<address>', response.data)

    def test_contact_social_links(self):
        from models import contact_info
        response = self.app.get('/contact')
        self.assertTrue(contact_info.social_links)
        for link in contact_info.social_links:
            self.assertIn(f'href="{link.url}"'.encode(), response.data)
        self.assertIn(b'rel="noopener noreferrer"', response.data)
        self.assertIn(b'opens in a new tab', response.data)

    def test_contact_nav_link(self):
        response = self.app.get('/')
        self.assertIn(b'href="/contact"', response.data)
        response = self.app.get('/contact')
        self.assertIn(b'aria-current="page"', response.data)

    def test_contact_empty_states(self):
        import views
        from models import ContactInfo
        original = views.contact_info
        try:
            views.contact_info = ContactInfo(name="", email="")
            response = self.app.get('/contact')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Contact details are not available right now.', response.data)
            self.assertIn(b'No social media links available yet.', response.data)
            self.assertNotIn(b'<dl', response.data)
        finally:
            views.contact_info = original

    def test_contact_post_not_allowed(self):
        self.assertEqual(self.app.post('/contact').status_code, 405)

if __name__ == '__main__':
    unittest.main()