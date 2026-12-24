from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from core.database import get_db
from core import models
from . import schemas

router = APIRouter(
    prefix="/workouts",
    tags=["workouts"]
)


@router.get("/", response_model=list[schemas.WorkoutResponse])



def get_all_workouts(db: Session = Depends(get_db)):
     
    """
    Retrieves all workouts from the database, including their exercises, sets, and reps.
    """
     
    workouts = db.query(models.Workout).options(         
       joinedload(models.Workout.items).joinedload(models.WorkoutItem.exercise)
        ).all()
    return workouts

    


@router.get("/{identifier}", response_model=schemas.WorkoutResponse)
def get_workout(identifier: str, db: Session = Depends(get_db)):
    """
    get a workout, connecting the workouts table and workout-items table.
    then checking if the input was either a string or a name then returning the information based on that.
    """

    # Creating a query connecting The workout table with workoutitems table.
    # Doing that in order to make sure the searching process is fast and smooth.

    query = db.query(models.Workout).options(
        joinedload(models.Workout.items).joinedload(models.WorkoutItem.exercise)
    )

    # Look for all the WorkoutItems connected to this workout, and check for both ID
    # and by the workouts name

    if identifier.isdigit():
        workout = query.filter(models.Workout.id == int(identifier)).first()
    else:
        workout = query.filter(models.Workout.name == identifier).first()

    if not workout:
        raise HTTPException(status_code=404, detail=f"Workout '{identifier}' not found")
    return workout


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_new_workout(
    workout_data: schemas.WorkoutCreate, db: Session = Depends(get_db)
):
    """
    creating a new workout, doing the following:
    1. Find all the exercise names and make sure they are unique
    2. Creating a lookup table in order to find exercise names later
    3. Make sure there are no missing exercises.
    4. Try to create a new workout, if it doesn't work - do a rollback.
    """    
    
    #creating a set of names of all the workout exercise names,
    #using a set property in order to create a unique list of all the names
    

    exercise_names = {item.exercise_name for item in workout_data.items}

    # Return a list of sqlalchemy objects
    # for finding all the exercises that are in the exercise_names list

    exercises = (
        db.query(models.Exercise).filter(models.Exercise.name.in_(exercise_names)).all()
    )

    # Create a dictionary (a lookup table) of all the exercise names and ids in order
    # to create an easier access later.

    exercise_map = {ex.name: ex.id for ex in exercises}

    # make sure there are no missing exercises, if there are - raise a 404 error

    missing = exercise_names - set(exercise_map.keys())
    if missing:
        raise HTTPException(
            status_code=404,
            detail=f"Exercises not found in library: {', '.join(missing)}",
        )

    try:
        new_workout = models.Workout(name=workout_data.name)
        db.add(new_workout)
        db.flush()

        for item in workout_data.items:
            db.add(
                models.WorkoutItem(
                    workout_id=new_workout.id,
                    exercise_id=exercise_map[item.exercise_name],
                    sets=item.sets,
                    reps=item.reps,
                )
            )

        db.commit()
        return {"message": "Workout successfully created", "workout_id": new_workout.id}

    # if anything goes wrong make sure to do a rollback
    except Exception as e:
        db.rollback()
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workout(workout_id: int, db: Session = Depends(get_db)):
    """
    make sure a workout exists - if yes delete it, if not throw a 404 and not delete the workout
    """
    workout = db.query(models.Workout).filter(models.Workout.id == workout_id).first()
    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    db.delete(workout)
    db.commit()
    return None
