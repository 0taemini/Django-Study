from django.http import HttpResponse

print("apple views.py 모듈 로딩")

def index(request):
    print("apple index 함수 실행")
    return HttpResponse(request.method)


def pie(request):
    return HttpResponse("파이 맛있다")


print("apple 모듈 로딩 끝")