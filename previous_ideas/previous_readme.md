# PERSONAL WORKOUT BUILDER
### Video Demo: <ADD-URL-AFTER-FINISHING-VIDEO>
### Description: Create a custom, easy to implement workout builder, minimal and friendly to all levels


## Technologies im going to use:
1. It is going to be terminal based for now
2. Use python for easy and comfortable development
3. Store infomation locally using sqlite3

**Use 25 exercises for this project to not overcomplicate things**

## Workout Information:

There will be different styles of workouts: Weight training, Calithentics, General-Movement, Mobility+Flexibity, __Cardio, Explosive__
One exercise can have more than one type of style:

for example: an exericse with 15+ reps will be a form of cardio like pushups can be explosive or cardio based but can not be both

Each exercise will have these properties:
* Range of motion (Full ROM, Partial Reps, Something else specific that you can change for yourself)
* Reps ( 1-3 = Max Strength **add_warning**, 3-8 = Strength, 8-15 = middle-ground, 15+ - muscle edurance and recovery/ general health)
* Intention\Focus ( Strength, Cardio, Mobility/Flexibilty, Rehab, Expolsive Power, General Movement, General Body Health)
* DIFFICULTY - beginner, intermidiete, advanced
* Time of rest (0-60sec = endurance focus, 60-180sec = strength focus, 180+ = max strength)
* Target Area:

             LOWER BODY
     SQUAT BASED    HINGE BASED

              UPPER BODY

        PULL BASED   PUSH BASED


                                 "CORE"

 trunk stablization  spine-flexion spine-extension  side-bending  ROTATIONS



### I am creating an API for a future project, using pyton FastAPI - API creation and SQLAlchemy+sqlite3 - db
### using pydantic for validation

creating a csv file with all the information of the exercises i'll draw it from

I need to create: (thought about these Ideas by myself, refined by gemini)

[] Import all the exercise information from the csv file

[] Build the SQLAlchemy tables (Exercise, Workout, WorkoutItem)

[] Connect SQLAlchemy to the database

[] Write the Pydantic models to check the incoming and outgoing data.

[] database logic including:
      a. Workout creation
      b. Workout deletion
      c. Add an exercise to a workout
      d. Remove an exercise from a workout


[] create the api, using FastAPI for creating endpoints, connecting everything together as well as JSON parsing for the future


