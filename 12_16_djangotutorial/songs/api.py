from ninja import Router, Schema

router = Router()

# 곡 목록 조회
@router.get("/")
def songs_list(request):
    return {
        "message": "곡 목록 조회"
    }

# 곡 상세 조회
@router.get("/{song_id}")
def get_song(request, song_id: int):
    return {
        "song_id": song_id
    }

# 곡 검색
@router.get("/search")
def song_search(request, keyword: str, limit: int=10):
    return {
        "keyword": keyword,
        "limit": limit
    }
