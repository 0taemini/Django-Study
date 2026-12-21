from ninja import NinjaAPI
# 설치한 패키지 이름은 django-ninja이지만 python에서 import할 때 사용하는 모듈 이름은 ninja임

from polls.api import router as polls_router
from envents.api import router as events_router

api = NinjaAPI()
# API의 엔드포인트와 설정을 관리하는 객체를 생성하는 코드임
# 이 객체에 URL, HTTP 메서드, 인증 방식, API 문서 관련 설정 등을 등록할 수 있음

api.add_router("/polls/", polls_router)
api.add_router("/events", events_router)




# 해당 함수를 /add 경로의 HTTP GET 요청을 처리하는 함수로 등록함
# Java의 @GetMapping과 역할은 유사하지만, Python에서는 데코레이터가 함수의 등록이나 동작 확장에 실제로 사용된다는 차이가 있음
#   즉, 한가지 목적만으로 사용하는게 아닌 여러가지 목적으로 사용됨.
@api.get("/add") 
def add(request, a: int, b: int):
    return {"result": a + b}

# request: Django의 HTTP 요청 객체
# a: int 정수형 Query Parameter
# b: int 정수형 Query Parameter
# 현재 URL에 Path Parameter가 정의되어 있지 않으므로 a와 b는 Query Parameter로 처리 됨


@api.get("/hello")
def hi(request, name: str):
    return {"message": "hello, "+name}


@api.get("/multiply")
def multiply(request, a: int, b: int):
    return { "result": a*b}

@api.get("/check-age")
def check_age(request, name: str, age: int):
    is_adult = "true"
    if age<20:
        is_adult = "false"

    return {
        "name": name,
        "age": age,
        "is_adult": is_adult
        }
