import csv
from pathlib import Path

from pydantic import BaseModel
from core.database import SessionLocal
from core.models import Exercise


class ExerciseCSV(BaseModel):
    """
    Pydantic model for validating exercise data imported from CSV.
    Ensures that each row contains the necessary fields before insertion into the DB.
    """

    name: str
    target_area: str
    difficulty: str
    main_motion: str


def sync_exercises_from_csv(filepath: str):
    """
    Synchronizes the exercise library in the database with the provided CSV file.
    Performs an upsert: updates existing exercises by name or creates new records.
    """
    db = SessionLocal()
    try:
        with open(filepath, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # unpack a  csv row into a python object
                valid_data = ExerciseCSV(**row)
                exists = (
                    db.query(Exercise).filter(Exercise.name == valid_data.name).first()
                )

                if exists:
                    for key, value in valid_data.model_dump().items():
                        setattr(exists, key, value)
                else:
                    db.add(Exercise(**valid_data.model_dump()))

            db.commit()
            print("Successfully synced exercise library from CSV.")
    except Exception as e:
        print(f"Sync failed: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    # Get the project root directory (two levels up from this script)
    BASE_DIR = Path(__file__).resolve().parent.parent
    csv_path = BASE_DIR / "data" / "exercises.csv"
    sync_exercises_from_csv(str(csv_path))
