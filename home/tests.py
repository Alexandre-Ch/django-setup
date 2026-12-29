from unittest.mock import AsyncMock, patch

from django.contrib import admin
from django.test import TestCase

from .models import Post


class HomePageTests(TestCase):
    def test_home_page_is_available(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<h1>Bem-vindo ao projeto Django</h1>', html=True)
        self.assertContains(response, 'Esta página utiliza herança de templates.')

    def test_post_view_returns_hello_world(self):
        response = self.client.get('/post/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello World')


class PostAdminTests(TestCase):
    def test_post_is_registered_in_admin(self):
        self.assertIn(Post, admin.site._registry)

    def test_admin_url_is_available(self):
        response = self.client.get('/admin/')

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith('/admin/login/'))


class AsyncViewTests(TestCase):
    @patch('home.views.asyncio.sleep', new_callable=AsyncMock)
    @patch('home.views.httpx.AsyncClient')
    def test_async_view_returns_http_response(self, async_client_mock, sleep_mock):
        response_mock = AsyncMock()
        response_mock.status_code = 200
        async_client_mock.return_value.__aenter__.return_value.get.return_value = response_mock

        response = self.client.get('/async/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Async HTTP request: 200')
        self.assertEqual(sleep_mock.await_count, 5)
