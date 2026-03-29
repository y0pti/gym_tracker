# Gym Diary & Nutrition Tracker

**Python**

## Purpose

The goal of the project is to develop an interactive web application that, based on user inputs and defined mathematical models (calculating training volume, BMI, caloric intake, and macronutrients), allows for comprehensive tracking of workouts, dietary habits, and personal physical metrics.

## System Modules

- **app.py** - main user interface and database interaction
- **main.py** - project core containing class definitions and calculation logic
- **test_main.py** - a set of automated tests for logic validation
- **fitness_tracker.db** - local database (created automatically upon execution)

## Model architecture

- Classes: **Workout**, **Meal**, and **User** in the **main.py** file
- Object-oriented design utilizing Type Hints and Docstrings (PEP 257 standard)
- **Workout**: calculates total training volume (tonnage) based on lifted weight, repetitions, and sets
- **Meal**: dynamically calculates calories and absolute values of macronutrients (proteins, fats, carbohydrates) adjusted to the actual portion weight
- **User**: profile management and Body Mass Index (BMI) calculation
- Data layer: relational **SQLite3** database for persistent history storage
- Analytical layer: utilizes **Pandas** for data aggregation, filtering (finding personal records), and data preparation for visualization

## Data Processing and Workflow

- Generating user inputs (workouts, meals, profile) through interactive forms in **app.py**
- The application performs CRUD operations (Create, Read, Update, Delete) for secure data recording and updating in SQLite
- Workout history is visualized using line charts to track progress for specific exercises
- Daily caloric intake calculation based on the summarization of data from a selected day
- Dynamic user profile update with WHO-standard color indication for BMI

## Evaluation and testing

- The test suite is implemented separately in the **test_main.py** file
- Basic unit tests (**PyTest** library) verify the accuracy of mathematical calculations (calories, volume, BMI precision) using known values
- Property-based testing (**Hypothesis** library) is used to check edge cases
- Hypothesis generates hundreds of random inputs (e.g., extreme weights, massive number of repetitions), proving the application's stability and error handling
- Testing results ensure that the models do not return negative values for volume or calories under any valid inputs

## Used libraries

- Streamlit
- Pandas
- PyTest
- Hypothesis
- SQLite3 (built-in)

---
**Author:** Yevhenii Bondar 