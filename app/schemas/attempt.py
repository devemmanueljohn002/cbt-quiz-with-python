from pydantic import BaseModel

class AttemptCreate(BaseModel):
    quiz_id: int
    score: int