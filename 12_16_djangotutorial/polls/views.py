# from django.shortcuts import render

# # Create your views here.

from django.http import HttpResponse

print("views.py 모듈 로딩")


def index(request):
    print("index 함수 실행")
    return HttpResponse("hi")

def info(request):
    return HttpResponse(request.path)

print("모듈 로딩 끝")

