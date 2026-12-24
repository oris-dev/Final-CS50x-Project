from pydantic import BaseModel
from typing import Optional


class ExerciseBase(BaseModel):
    name: str
    target_area: str
    difficulty: str
    main_motion: str


class ExerciseCreate(ExerciseBase):
    """ "
    Creating a seprate exercise create schema in order to secure future updates if I'll
    want to add a secret key, as well be more secure in case of injections and being able
    to see which flags for example will be sent.
    """

    pass


class ExerciseUpdate(BaseModel):
    """
    I am creating a different schema for updating exercises - cause I don't need to have
    every field, I can just update one field.
    """

    name: Optional[str] = None
    target_area: Optional[str] = None
    difficulty: Optional[str] = None
    main_motion: Optional[str] = None


class ExerciseResponse(ExerciseBase):
    """
    Here, its written in this manner cause when I use ExerciseBase it doesn't have
    an ID cause its generated from the database. and then I take all the other stuff
    from ExerciseBase.
    """

    id: int

    class Config:
        from_attributes = True
