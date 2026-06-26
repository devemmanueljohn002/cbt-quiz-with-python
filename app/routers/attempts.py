from fastapi import APIRouter

router = APIRouter(
    prefix="/attempts",
    tags=["Attempts"]
)

@router.get("/")
def get_attempts():
    return {"message": "All attempts"}