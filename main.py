from fastapi import FastAPI
from api.exercises.router import router as exercises_router
from api.workouts.router import router as workouts_router

app = FastAPI(
    title="Fitness App API",
    description="An API created for my final CS50 Project",
    version="1.0.0"
)

# Include the routers for the exercises and workouts.
app.include_router(exercises_router)
app.include_router(workouts_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Fitness App API. Visit /docs for documentation."}
