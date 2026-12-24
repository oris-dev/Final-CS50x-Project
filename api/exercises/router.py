from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.database import get_db
from core import models
from . import schemas

router = APIRouter(prefix="/exercises", tags=["exercises"])


# routing here for getting  all the exercises,creating a new one, deleting and updating
# an exercise that already exists


@router.get("/", response_model=list[schemas.ExerciseResponse])
def get_all_exercises(db: Session = Depends(get_db)):

    return db.query(models.Exercise).all()


@router.post(
    "/", response_model=schemas.ExerciseResponse, status_code=status.HTTP_201_CREATED
)
def add_exercise(exercise: schemas.ExerciseCreate, db: Session = Depends(get_db)):
    """
    Adding an exercise to the main database, while making sure to not repeat the same name
    """

    existing_exercise = (
        db.query(models.Exercise).filter(models.Exercise.name == exercise.name).first()
    )
    if existing_exercise:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Exercise with name '{exercise.name}' already exists.",
        )

    new_exercise = models.Exercise(
        name=exercise.name,
        target_area=exercise.target_area,
        difficulty=exercise.difficulty,
        main_motion=exercise.main_motion,
    )
    db.add(new_exercise)
    db.commit()
    db.refresh(new_exercise)
    return new_exercise


@router.patch("/{exercise_id}", response_model=schemas.ExerciseResponse)
def update_exercise(
    exercise_id: int,
    exercise_update: schemas.ExerciseUpdate,
    db: Session = Depends(get_db),
):
    """
    updating an exercise, making sure an instance already exists.
    """

    # checking if an instance of the exercise's id already exists, if not throw a 404

    db_exercise = (
        db.query(models.Exercise).filter(models.Exercise.id == exercise_id).first()
    )

    if not db_exercise:
        raise HTTPException(status_code=404, detail="Exercise not found")

    # choose only the parts that got update and update them
    update_data = exercise_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_exercise, key, value)

    db.commit()
    db.refresh(db_exercise)
    return db_exercise


@router.delete("/{exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_exercise(exercise_id: int, db: Session = Depends(get_db)):
    """
    deleting an exercise, making sure an instance already exists.
    """
    # checking if an instance of the exercise's id already exists, if not throw a 404
    

    db_exercise = (
        db.query(models.Exercise).filter(models.Exercise.id == exercise_id).first()
    )
    if not db_exercise:
        raise HTTPException(status_code=404, detail="Exercise not found")

    db.delete(db_exercise)
    db.commit()
    return None
