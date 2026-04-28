import sqlite3 
import streamlit as st
import pandas as pd
from main import Workout, Meal, User

@st.cache_resource
def init_connection() -> sqlite3.Connection:
    """Creates and caches a connection to the SQLite database."""
    return sqlite3.connect("fitness_tracker.db", check_same_thread=False)
    
conn = init_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    exercise TEXT,
    weight INTEGER,
    reps INTEGER,
    sets INTEGER,
    date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS meals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    protein REAL,
    fat REAL,
    carbs REAL,
    weight REAL,
    date TEXT,
    kkal INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    weight REAL,
    height INTEGER,
    bmi REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS exercises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    exercise TEXT
)
""")

conn.commit()

st.title('Your Gym Diary')

tab_workouts, tab_meals, tab_profile = st.tabs(['Workouts', 'Meals', 'Profile'])

with tab_workouts:

    st.subheader('Workout Diary')
    new_exercise = st.text_input('Name of exercise', help="Enter name of exercise")

    if st.button('Save new exercise'):
        if new_exercise:
            cursor.execute(
                "INSERT INTO exercises (exercise) VALUES (?)", 
                (new_exercise,)
            )
            conn.commit()
            st.success(f"Exercise {new_exercise} have been added")

    cursor.execute("SELECT exercise FROM exercises")
    exercises = cursor.fetchall()
    exercise_list = [i[0] for i in exercises]
    if not exercise_list:
        exercise_list = ["Choose the exercise"]

    selected_ex = st.selectbox("Name of exercise", exercise_list, help="Choose the exercise")
    weight = st.number_input('Weight', min_value=0.0, help="Enter the weight used")
    reps = st.number_input('Reps', min_value=1, help="Enter number of reps")
    sets = st.number_input('Sets', min_value=1, help="Enter number of sets")
    date_wrk = st.date_input('Workout Date')

    if st.button('Save workout'):
        new_workout = Workout(exercise_name=selected_ex, weight=weight, reps=reps, sets=sets, workout_date=date_wrk)
        total_volume = new_workout.calculate_volume()
        cursor.execute(
            "INSERT INTO workouts (exercise, weight, reps, set, date) VALUES (?, ?, ?, ?, ?)", 
            (selected_ex, weight, reps, sets, date_wrk)
        )
        conn.commit()
        st.success(f'Workout has been saved! Volume: {total_volume} kg')

    st.divider()
    st.subheader('Your Workout History')
    df = pd.read_sql_query("SELECT * FROM workouts", conn)
    choosed_ex = st.selectbox('Choose exercise for analytics', exercise_list)
    filtered_df = df[df['exercise'] == choosed_ex]
    filtered_df = filtered_df.set_index('date')
    st.line_chart(filtered_df['weight'])

with tab_meals:
    st.subheader('Food Diary')
    dish_name = st.text_input('Name of dish', help="Enter name of dish")
    protein = st.number_input('Protein per 100 g', min_value=0.0, help="Enter the amount of protein per 100 grams.")
    carbohydrates = st.number_input('Carbohydrates per 100 g', min_value=0.0, help="Enter the amount of carbohydrates per 100 grams.")
    fat = st.number_input('Fat per 100 g', min_value=0.0, help="Enter the amount of fat per 100 grams.")
    dish_weight = st.number_input('Weight of the dish (g)', min_value=1.0, help="Enter the total weight of portion in grams.")
    meal_date = st.date_input('Meal Date')

    if st.button('Save dish'):
        new_dish = Meal(name=dish_name, protein=protein, carbohydrates=carbohydrates, fat=fat, weight=dish_weight, meal_date=meal_date)
        total_kkal = new_dish.calculate_calories()
        real_protein, real_fat, real_carbs = new_dish.calculate_macros()
        cursor.execute(
            "INSERT INTO meals (name, protein, fat, carbs, weight, kkal, date) VALUES (?, ?, ?, ?, ?, ?, ?)", 
            (dish_name, real_protein, real_fat, real_carbs, dish_weight, total_kkal, meal_date)
        )
        conn.commit()
        st.success(f'Dish has been saved! Kkal: {total_kkal}')

    st.divider()
    st.subheader('Your Meal History')
    ml_df = pd.read_sql_query("SELECT * FROM meals", conn)
    choosed_day = st.date_input('Choose day')
    analytic_kkal = ml_df[ml_df['date'] == str(choosed_day)]
    st.dataframe(analytic_kkal)
    totals = analytic_kkal[['protein', 'fat', 'carbs', 'kkal']].sum()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric('Protein:', f'{totals["protein"]} g')
    col2.metric('Fat:', f'{totals["fat"]} g')
    col3.metric('Carbohydrates:', f'{totals["carbs"]} g')
    col4.metric('Kkal:', totals['kkal'])

with tab_profile:
    user_df = pd.read_sql_query('SELECT * FROM user', conn)
    if not user_df.empty:
        current_name = user_df['name'][0]
        st.subheader(f'Welcome, {current_name}!')
        current_bmi = user_df['bmi'][0]
        st.metric('Your BMI:', current_bmi)
        if current_bmi < 18.5:
            st.info('Your BMI too low. Eat more!')
        elif 18.5 <= current_bmi < 25:
            st.success('Your BMI is good!')
        else: 
            st.warning('Your BMI too high!')

    st.subheader('Profile')
    user_name = st.text_input('Name', help="Enter your name")
    user_weight = st.number_input('Weight', min_value=1.0, help="Enter your weight in kilograms")
    user_height = st.number_input('Height', min_value=1, help="Enter your height in centimeters.")
    if st.button('Save profile'):
        new_user = User(name=user_name, weight=user_weight, height=user_height)
        user_bmi = new_user.calculate_bmi()
        cursor.execute(
            'UPDATE user SET name = ?, weight = ?, height = ?, bmi = ? WHERE id = 1', 
            (user_name, user_weight, user_height, user_bmi)
        )
        conn.commit()
        st.success('User`s data has been updated')
        st.rerun()

    st.divider()
    st.subheader('Achievements')
    workouts_df = pd.read_sql_query('SELECT * FROM workouts', conn)
    if not workouts_df.empty:
        st.subheader('Personal Records')
        unique_ex = workouts_df['exercise'].unique()
        choosed_ex_2 = st.selectbox('Choose the exercise', unique_ex)
        filtered_df_2 = workouts_df[workouts_df['exercise'] == choosed_ex_2]
        max_weight = filtered_df_2['weight'].max()
        st.metric('Your record weight is:', f'{max_weight} kg')
    else:
        st.text('No exercises found')