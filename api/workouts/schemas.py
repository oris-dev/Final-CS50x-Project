from pydantic import BaseModel
from typing import List

class WorkoutItemResponse(BaseModel):
    """
everytime I use from attributes = True is because I am translating an sqlalchemy
object into a dictionary like pydantic usually returns (just in the responses)

"""
    exercise_name: str
    sets: int
    reps: int

    class Config:
        from_attributes = True

class WorkoutResponse(BaseModel):
    id: int
    name: str
    items: List[WorkoutItemResponse]

    class Config:
        from_attributes = True



#The create schemas do not need 'from_attributes' cause they handle JSON(dictionaries)
#not SqlAlchemy objects


class WorkoutItemCreate(BaseModel):
    exercise_name: str
    sets: int
    reps: int

# While creating a workout I need to connect each workout to all the exercises it has

class WorkoutCreate(BaseModel):
    name: str
    items: List[WorkoutItemCreate]
