# Personal Workout Builder API (CS50 Final Project)

#### Video Demo: [https://www.youtube.com/watch?v=x2YPsrn-d7U]

## Overview
This is a workout builder API, for my final CS50 project. I wanted to take a challenge and create something I would like to use in the future, to build a fully functional applciation for creating workouts and managing exercise libraries. I want to make it simple but yet effective(yet even simplified a bit more to make this achieveable in this project without making my brain expload haha)

So this is a RESTful API, meaning it uses 4 main HTTP methods to communicate: read,write,update and delete. I tried to make the best of making it easy to use with an option to build workouts with a reason and logic behind them that is not so complicated.

## How I built this project and why?

### Motivation (The Why)
As a former fitness trainer, I’ve seen firsthand how overwhelming it can be for beginners to start their fitness journey. I wanted to build a simple, effective tool to help manage exercises and create workouts without the complexity often found in commercial apps.

Additionally, as someone living with ADHD, I find that creating minimal, meaningful applications is a powerful way to improve daily life—both for myself and for others. This project serves as a functional foundation for a future full-stack application I plan to develop.

### Development Process (The How)
I began by mapping out the core logic and requirements (which can be seen in my initial `previous_readme.md`). I chose a **Feature-Based Architecture** to ensure the codebase remains scalable and easy to navigate as the project grows.

#### Academic Honesty & AI Disclosure
In compliance with CS50’s Academic Honesty policy, I want to be transparent about my use of AI. I utilized **Gemini** as a research and teaching assistant throughout the development process. Specifically, AI helped me:
* **Refine the Architecture:** I proposed the initial ideas, and used Gemini to help structure, anyalze and develop my project - like a teacher would.
* **Learn Complex Syntax:** I used AI to better understand FastAPI's dependency injection system and SQLAlchemy's Many-to-Many relationship patterns.
* **Research Assistant:** I used AI to explore different development approaches and to clarify my own thought process when designing the database schema.

While I used AI as a guide, I have personally written and validated all the code in this project to ensure a deep understanding of its functionality.

## Architectural Design
The application utilizes a **Feature-Based Architecture** to ensure scalability and maintainability as the codebase grows.

### Directory Tree
```text
project/
├── api/
│   ├── exercises/
│   │   ├── router.py      # Exercise CRUD endpoints
│   │   └── schemas.py     # Pydantic validation models specific for exercise CRUD operations
│   └── workouts/
│       ├── router.py      # Workout creation/lookup endpoints
│       └── schemas.py     # Pydantic validation models specific for workout creation,lookup and deletion
├── core/
│   ├── database.py        # SQLite connection & session management
│   └── models.py          # SQLAlchemy ORM definitions
├── data/
│   └── exercises.csv      # Initial seed data that grab_data uses
├── scripts/
│   └── grab_data.py       # DB synchronization script that updates the db based on exercises.csv
└── main.py                # FastAPI application entry point - connecting both workout and exercise routers
```

## Database Schema

the application relies on a relational data model to handle many to many relationships. I created because I needed some sort of a connection between an exercise and a workout, because an exercise in the master table is without sets and reps and specific information for the workout, the "workout_items" table acts as a bridge between the two tables.

*   **`exercises` Table:** The master catalog of unique movements.
*   **`workouts` Table:** User-defined training sessions (e.g., "Monday Push Day").
*   **`workout_items` (Association Table):** Bridges the Many-to-Many relationship


## Technical Stack
*   **FastAPI**
*   **SQLAlchemy**
*   **Pydantic**

## Key Concepts

1. Atomic Transactions

atmoic transaction is a database concept making sure that database operations are
treated as a single all or nothing units. meaning if I make a request to the database and a single thing doesn't match the request will fail.

## 2. Dependency Injection (and `Depends()`)

Dependency Injection means to use different functions to make it a more readable, understandable function - with more safety.

For example:

```python
def get_all_exercises(db: Session = Depends(get_db)):
```

each time the function is called, a new session is created, making creating a secure path to get the databases's information and closing it before executing the functions code, making the code more organized, accsesable and secure.

## 3. RESTful API

Restful API means that my application follows the standard web protocols:
* GET
* POST
* PATCH
* DELETE

these are standard HTTP methods for managing my data in a simple, stateless way.


## 4. Feature-Based Architecture

I've organized the file strucutre based on features, meaning if I want to expand things in the future I can do it without too many complications - no "destorying" the current folder structure.

## 5. Object-Relational Mapping

I used **SQLAlchemy** instead of writing raw SQL strings, It makes interacting with the database much easier and more readable. also makes my code more pythonic!


## 6. Data Validation & Serialization (Pydantic)

I used pydantic in order to send more secure and checked information into my database.
doing to main actions to the potentional future information:
1. Validating the information based on types and variables which are a must in order to send a request.
2. Serialization - Coverting sqlalcehmy db objects into simple and clean json.

## 7. Many-to-Many Relationships & Association Tables

I have modeled a "many-to-many" relationship between the workout database and the exercises code base, using workout-item table.

because the database will have multiple workouts from multiple different base exercises, each exercise will have different propertities like sets and reps which needs to be unqique to every workout potentially. I thought this way will be more effcient and clear to understand.


## Features
* **Master Exercise Library:** Full CRUD capabilities (Create, Read, Update/Patch, Delete) to maintain a dynamic catalog of exercises along with relevant metadata (target area, difficulty, main motion).
* **Dynamic Workout Assembly:** Create custom workouts by bridging existing exercises using an association table (`WorkoutItem`), capturing specific sets and repetitions without cluttering the master library.
* **Flexible Lookup Mechanisms:** Retrieve specific workout routines by either their unique Integer ID or their user-defined string name.
* **Data Synchronization:** An included synchronization script dynamically parses CSV data to seamlessly seed, update, or initialize the master SQLite database.

## API Usage Examples

### Constructing a Workout
**POST** `/workouts/`
```json
{
  "name": "Monday Push Day",
  "items": [
    {
      "exercise_name": "Bench Press",
      "sets": 4,
      "reps": 8
    },
    {
      "exercise_name": "Overhead Press",
      "sets": 3,
      "reps": 10
    }
  ]
}
```

### Retrieving a Workout
**GET** `/workouts/Monday Push Day`
*Example Response:*
```json
{
  "id": 1,
  "name": "Monday Push Day",
  "items": [
    {
      "exercise_name": "Bench Press",
      "sets": 4,
      "reps": 8
    },
    {
      "exercise_name": "Overhead Press",
      "sets": 3,
      "reps": 10
    }
  ]
}
```

## Installation and Execution

* make sure python is installed
* Important note: you must install everything in a python virtual enviorment:
  1. ```python
  python -m venv venv
  ```
 2.  ```bash
   source venv/bin/activate
   ```
  or:  `venv\Scripts\activate on Windows`


1.  **Environment Setup:** Ensure Python is installed, then install the required dependencies:
    ```bash
    pip install fastapi sqlalchemy pydantic uvicorn
    ```

2.  **Seed the Database:** Run the data synchronization script to build the initial exercise library(The database starts empty, without it - it won't get generated):
    ```bash
    python scripts/grab_data.py
    ```

3.  **Launch the Application:** Start the local development server:

    you can use both:

    ```bash
    fastapi dev main.py
    ```

    ```cmd
    `python -m uvicorn main:app --reload`
    ```
4.  **Explore the API:** Navigate to `http://127.0.0.1:8000/docs` to interact with the interactive Swagger documentation.


### On a more personal note

I know that this is not as customized as I want this to be, but I also wanted to create something I can finish and not be perfectionist about. I know this is not the most ideal way I wanted to create this, but I think this a good base-line for future development and applying all the ideas I've been taught in CS50 and accelrating them a bit.I wanted to use industry-standard frameworks in order to learn more useful tools for my arsenal while using the knowledge I gained in CS50.
This has been a blast, and I've learned so much from this and gained so much more passion for programming and creating new things that will create a good impact on some side of the world(hopefully). I just wanted to say thanks that you give us this amazing opportunity to learn and discover so much new information and knowledge.
