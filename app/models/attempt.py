from sqlalchemy import Column, Integer
from app.database.database import Base

class Attempt(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    quiz_id = Column(Integer)

    score = Column(Integer)