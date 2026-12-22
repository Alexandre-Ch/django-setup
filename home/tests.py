from django.test import TestCase


class HomePageTests(TestCase):
    def test_home_page_is_available(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'The install worked successfully! Congratulations!')

    def test_post_view_returns_hello_world(self):
        response = self.client.get('/post/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello World')
