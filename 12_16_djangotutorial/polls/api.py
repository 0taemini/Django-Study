from ninja import Router, Schema

router = Router()


class PollIn(Schema):
    question_text: str
    is_active: bool = True

# @router.get("/")
# def get_polls(request):
#     return {"message": "설문 목록 조회"}


@router.post("/")
def create_poll(request, payload: PollIn):
    return {
        "question_text": payload.question_text,
        "is_active": payload.is_active
    }

@router.get("/{poll_id}")
def get_poll(request, poll_id: int):
    return {
        "poll_id": poll_id
    }
