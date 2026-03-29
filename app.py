import sqlite3 
import streamlit as st
import pandas as pd
from main import Workout, Meal, User

conn = sqlite3.connect("fitness_tracker.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS workouts (
    cvik TEXT,
    vaha INTEGER,
    opakovani INTEGER,
    serie INTEGER,
    date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS meals (
    nazev TEXT,
    bilkoviny INTEGER,
    tuky INTEGER,
    sacharidy INTEGER,
    vaha INTEGER,
    date INTEGER,
    kkal INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS user (
    name TEXT,
    weight INTEGER,
    high INTEGER,
    bmi INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS exercises (
    exercise TEXT
)
""")

conn.commit()

st.title('Your Gym Diary')

tab_workouts, tab_meals, tab_profile = st.tabs(['Workouts', 'Meals', 'Profile'])

with tab_workouts:

    st.subheader('Workout Diary')
    new_exercise = st.text_input('Name of exercise')

    if st.button('Save new exercise'):
        if new_exercise:
            cursor.execute("INSERT INTO exercises (exercise) VALUES (?)", (new_exercise,))
            conn.commit()
            st.success(f"Exercise {new_exercise} have been added")

    cursor.execute("SELECT exercise FROM exercises")
    exercises = cursor.fetchall()
    exercise_list = [i[0] for i in exercises]
    if not exercise_list:
        exercise_list = ["Choose the exercise"]

    selected_ex = st.selectbox("Name of exercise", exercise_list)
    weight = st.number_input('Weight', min_value=0.0)
    reps = st.number_input('Reps', min_value=1)
    sets = st.number_input('Sets', min_value=1)
    date_wrk = st.date_input('Workout Date')

    if st.button('Save workout'):
        new_workout = Workout(selected_ex, weight, reps, sets, date_wrk)
        total_volume = new_workout.spocitej_objem()
        cursor.execute("INSERT INTO workouts (cvik, vaha, opakovani, serie, date) VALUES (?, ?, ?, ?, ?)", (selected_ex, weight, reps, sets, date_wrk))
        conn.commit()
        st.success(f'Workout has been saved! Volume: {total_volume} kg')

    st.divider()
    st.subheader('Your Workout History')
    df = pd.read_sql_query("SELECT * FROM workouts", conn)
    vybrany_cvik = st.selectbox('Choose exercise for analytics', exercise_list)
    filtered_df = df[df['cvik'] == vybrany_cvik]
    filtered_df = filtered_df.set_index('date')
    st.line_chart(filtered_df['vaha'])

with tab_meals:
    st.subheader('Food Diary')
    dish_name = st.text_input('Name of dish')
    protein = st.number_input('Protein per 100 g', min_value=0.0)
    carbohydrates = st.number_input('Carbohydrates per 100 g', min_value=0.0)
    fat = st.number_input('Fat per 100 g', min_value=0.0)
    dish_weight = st.number_input('Weight of the dish (g)', min_value=1.0)
    date_meal = st.date_input('Meal Date')

    if st.button('Save dish'):
        new_dish = Meal(dish_name, protein, carbohydrates, fat, dish_weight, date_meal)
        total_kkal = new_dish.spocitej_kalorie()
        real_protein, real_fat, real_carbs = new_dish.spocitej_bts()
        cursor.execute("INSERT INTO meals (nazev, bilkoviny, tuky, sacharidy, vaha, kkal, date) VALUES (?, ?, ?, ?, ?, ?, ?)", (dish_name, real_protein, real_fat, real_carbs, dish_weight, total_kkal, date_meal))
        conn.commit()
        st.success(f'Dish has been saved! Kkal: {total_kkal}')

    st.divider()
    st.subheader('Your Meal History')
    ml_df = pd.read_sql_query("SELECT * FROM meals", conn)
    vybrany_den = st.date_input('Choose day')
    analytic_kkal = ml_df[ml_df['date'] == str(vybrany_den)]
    st.dataframe(analytic_kkal)
    totals = analytic_kkal[['bilkoviny', 'tuky', 'sacharidy', 'kkal']].sum()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric('Protein:', f'{totals["bilkoviny"]} g')
    col2.metric('Fat:', f'{totals["tuky"]} g')
    col3.metric('Carbohydrates:', f'{totals["sacharidy"]} g')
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
    user_name = st.text_input('Name')
    user_weight = st.number_input('Weight', min_value=1.0)
    user_high = st.number_input('High', min_value=1)
    if st.button('Save profile'):
        new_user = User(user_name, user_weight, user_high)
        user_bmi = new_user.spocitej_bmi()
        cursor.execute('DELETE FROM user')
        cursor.execute('INSERT INTO user (name, weight, high, bmi) VALUES (?, ?, ?, ?)', (user_name, user_weight, user_high, user_bmi))
        conn.commit()
        st.success('User`s data has been updated')
        st.rerun()

    st.divider()
    st.subheader('Achievements')
    workouts_df = pd.read_sql_query('SELECT * FROM workouts', conn)
    if not workouts_df.empty:
        st.subheader('Personal Records')
        unique_ex = workouts_df['cvik'].unique()
        vybrany_cvik_2 = st.selectbox('Choose the exercise', unique_ex)
        filtered_df_2 = workouts_df[workouts_df['cvik'] == vybrany_cvik_2]
        max_wiegth = filtered_df_2['vaha'].max()
        st.metric('Your record wieght is:', f'{max_wiegth} kg')
    else:
        st.text('No have no exercise')

conn.close()