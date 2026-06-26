from fastapi import APIRouter

router = APIRouter(
    prefix="/quizzes",
    tags=["Quizzes"]
)

@router.get("/")
def get_quizzes():
    return {"message": "All quizzes"}