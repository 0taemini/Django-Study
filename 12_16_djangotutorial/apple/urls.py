from django.urls import path

from . import views

print("apple URL 등록 시작")

urlpatterns = {
    path("",views.index),
    path("pie/", views.pie),
}

print("apple URL 등록 완료")

