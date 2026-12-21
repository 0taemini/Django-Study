from django.shortcuts import get_object_or_404
from ninja import Router, PatchDict, Status

from .models import Event
from .schemas import EventIn, EventOut

router = Router()


@router.post("", response={201: EventOut})
def create_event(request, payload: EventIn):
    event = Event.objects.create(
        **payload.model_dump()
    )

    return event

@router.get("", response=list[EventOut])
def list_events(request):
    events = Event.objects.all()
    # Event.objects.all()의 반환 타입이 일반적인 Python 리스트가 아니라 QuerySet임
    # 반환 타입이 list[EventOut]인데 자동으로 Django Ninja가 변환해줌 
    # 그래서 JSON 형식이 됨
    return events

