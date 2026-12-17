from django.urls import path
#  path라는 메서드나 클래스를 가져올거다 근데 django라는 패키지의 url 모듈에서
# from이 그냥 경로임

from . import views
# 여기서 . 은 상대경로로 치면 현재 패키지임, 절대 경로로 치면 polls


print("URL 등록 시작")


urlpatterns = [
    path("", views.index, name="index"),
    path("info/",views.info, name="info"),
]

print("URL 등록 완료")
