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

    # --- Home screen redesign ---

    def test_index_extends_layout_single_document(self):
        html = self.app.get('/').data
        lower = html.lower()
        self.assertEqual(lower.count(b'<!doctype'), 1)
        self.assertEqual(lower.count(b'<html'), 1)
        self.assertEqual(lower.count(b'<footer'), 1)
        self.assertLess(html.index(b'<header'), html.index(b'Welcome to the Course Explainer'))
        self.assertGreater(html.index(b'<footer'), html.index(b'Go Programming Essentials'))

    def test_index_has_hero_and_cta(self):
        html = self.app.get('/').data
        self.assertIn(b'class="hero"', html)
        self.assertIn(b'href="#courses"', html)
        self.assertIn(b'id="courses"', html)
        self.assertIn(b'Browse courses', html)
        self.assertEqual(html.count(b'<h1'), 1)

    def test_index_renders_course_cards(self):
        from models import courses
        html = self.app.get('/').data
        self.assertEqual(html.count(b'class="card course-card"'), len(courses))
        for c in courses:
            self.assertIn(c.instructor.encode(), html)
            self.assertIn(c.duration.encode(), html)
        self.assertIn(b'class="pill">Routing<', html)
        self.assertIn(f'{len(courses)} courses available'.encode(), html)

    def test_index_view_course_links(self):
        from models import courses
        html = self.app.get('/').data
        for i in range(1, len(courses) + 1):
            self.assertGreaterEqual(html.count(f'href="/course/{i}"'.encode()), 2)
        self.assertIn(b'View course', html)

    def test_index_empty_state(self):
        import views
        original = views.courses
        try:
            views.courses = []
            response = self.app.get('/')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'No courses available yet.', response.data)
            self.assertNotIn(b'course-card', response.data)
            self.assertNotIn(b'href="/course/1"', response.data.split(b'<main')[1])
            self.assertNotIn(b'courses available<', response.data)
        finally:
            views.courses = original

    def test_index_more_topics_indicator(self):
        import views
        from models import Course
        original = views.courses
        try:
            views.courses = [Course("Many Topics", "Desc", "Ann", "1 week",
                                    ["A", "B", "C", "D", "E"])]
            html = self.app.get('/').data
            self.assertIn(b'+2 more', html)
            self.assertNotIn(b'class="pill">D<', html)
        finally:
            views.courses = original

    def test_nav_current_page(self):
        html = self.app.get('/').data
        self.assertIn(b'href="/" aria-current="page">Home', html)
        self.assertEqual(html.count(b'aria-current="page"'), 1)
        html = self.app.get('/contact').data
        self.assertIn(b'href="/contact" aria-current="page">Contact', html)
        self.assertEqual(html.count(b'aria-current="page"'), 1)

    def test_layout_has_skip_link_and_main_landmark(self):
        for path in ('/', '/contact', '/course/1'):
            html = self.app.get(path).data
            self.assertIn(b'href="#main"', html, path)
            self.assertIn(b'<main id="main"', html, path)
            self.assertEqual(html.lower().count(b'<footer'), 1, path)

    def test_static_css_uses_design_tokens_without_legacy_rules(self):
        response = self.app.get('/static/css/styles.css')
        self.assertEqual(response.status_code, 200)
        css = response.data
        response.close()
        self.assertIn(b'--primary:', css)
        self.assertIn(b'--space-4', css)
        self.assertNotIn(b'width: 80%', css)
        self.assertNotIn(b'.footer {', css)
        self.assertNotIn(b'Arial', css)

if __name__ == '__main__':
    unittest.main()