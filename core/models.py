from typing import List
from sqlalchemy import ForeignKey, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    """
 Base class for all the models, acts as a parent and 
 holds all the important metadata
"""
    pass


class Exercise(Base):
    """
    Represents an exercise in the master library.
    Contains metadata like target area, difficulty, and main motion.
    """

    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    target_area: Mapped[str] = mapped_column(String(50), nullable=True)
    difficulty: Mapped[str] = mapped_column(String(40), nullable=True)
    main_motion: Mapped[str] = mapped_column(String(40), nullable=True, index=True)


class Workout(Base):
    """
    This is a workout session, it consists of a name and a collection
    of workout-items = exercises that are in the workout.
    """
    
    __tablename__ = "workouts"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(70), unique=True)

    items: Mapped[List["WorkoutItem"]] = relationship(
        back_populates="workout", cascade="all, delete-orphan"
    )


class WorkoutItem(Base):
    """
    A table that links Workouts to Exercises.
    Includes specific training data like sets and repetitions for each exercise.
    """

    __tablename__ = "workout_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    workout_id: Mapped[int] = mapped_column(ForeignKey("workouts.id"))
    exercise_id: Mapped[int] = mapped_column(ForeignKey("exercises.id"))

    sets: Mapped[int] = mapped_column(Integer)
    reps: Mapped[int] = mapped_column(Integer)

    workout: Mapped["Workout"] = relationship(back_populates="items")
    exercise: Mapped["Exercise"] = relationship()

    # create an easier way to see an exercises name instead of seeing an exercise id

    @property
    def exercise_name(self) -> str:
        return self.exercise.name if self.exercise else "Unkown/deleted exercise" 
