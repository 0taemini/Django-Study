"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

from .api import api

print("root URL 등록 시작")

urlpatterns = [
    path('apple/', include("apple.urls")),
    path('polls/', include("polls.urls")), # polls/로 시작하는 경로가 들어오면 앞부분을 제외하고 나머지 URL 경로 처리를 polls/urls.py에 위임
    path('apple/', include("apple.urls")),
    path("api/", api.urls),
    path("api/",api.urls),
    path('admin/', admin.site.urls),
]

print("root URL 등록 완료")


