import asyncio

import httpx
from django import get_version
from django.http import HttpResponse
from django.views.generic import TemplateView

from .models import Post


class HomeView(TemplateView):
    template_name = 'home/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['django_version'] = get_version()
        context['posts'] = Post.objects.filter(status=1)
        return context


def post(request):
    return HttpResponse("Hello World")


async def http_call_async(request):
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)

    async with httpx.AsyncClient() as client:
        response = await client.get("https://httpbin.org/")

    return HttpResponse(f"Async HTTP request: {response.status_code}")
