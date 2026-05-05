import streamlit as st
import pandas as pd
from sqlalchemy.orm import Session
from main import Workout, Meal, User, ExerciseList, init_db

@st.cache_resource
def get_engine():
    """Creates and caches the SQLAlchemy engine."""
    return init_db()
    
engine = get_engine()

st.title('Your Gym Diary')

tab_workouts, tab_meals, tab_profile = st.tabs(['Workouts', 'Meals', 'Profile'])

with tab_workouts:
    st.subheader('Workout Diary')
    new_exercise = st.text_input('Name of exercise', help="Enter name of exercise")
    with Session(engine) as session:
        if st.button('Save new exercise'):
            if new_exercise:
                session.add(ExerciseList(exercise=new_exercise))
                session.commit()
                st.success(f"Exercise {new_exercise} has been added")

        exercises = session.query(ExerciseList.exercise).all()
        exercise_list = [i[0] for i in exercises]
        if not exercise_list:
            exercise_list = ["Choose the exercise"]

        selected_ex = st.selectbox("Name of exercise", exercise_list, help="Choose the exercise")
        weight = st.number_input('Weight', min_value=0.0, help="Enter the weight used")
        reps = st.number_input('Reps', min_value=1, help="Enter number of reps")
        sets = st.number_input('Sets', min_value=1, help="Enter number of sets")
        date_wrk = st.date_input('Workout Date')

        if st.button('Save workout'):
            new_workout = Workout(exercise=selected_ex, weight=weight, reps=reps, sets=sets, date=date_wrk)
            total_volume = new_workout.calculate_volume()
            session.add(new_workout)
            session.commit()
            st.success(f'Workout has been saved! Volume: {total_volume} kg')

    st.divider()
    st.subheader('Your Workout History')
    df = pd.read_sql_table("workouts", engine)
    if not df.empty:
        choosed_ex = st.selectbox('Choose exercise for analytics', exercise_list)
        filtered_df = df[df['exercise'] == choosed_ex]
        if not filtered_df.empty:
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
        temp_dish = Meal(name=dish_name, protein=protein, carbohydrates=carbohydrates, fat=fat, weight=dish_weight, date=meal_date, kcal=0)
        total_kcal = temp_dish.calculate_calories()
        real_protein, real_fat, real_carbs = temp_dish.calculate_macros()
        new_dish = Meal(name=dish_name, protein=real_protein, fat=real_fat, carbohydrates=real_carbs, weight=dish_weight, date=meal_date, kcal=total_kcal)

        with Session(engine) as session:
            session.add(new_dish)
            session.commit()
            st.success(f'Dish has been saved! kcal: {total_kcal}')

    st.divider()
    st.subheader('Your Meal History')
    ml_df = pd.read_sql_table("meals", engine)
    choosed_day = st.date_input('Choose day')

    if not ml_df.empty:
        ml_df['date'] = pd.to_datetime(ml_df['date']).dt.date
        analytic_kcal = ml_df[ml_df['date'] == choosed_day]
        st.dataframe(analytic_kcal)

        totals = analytic_kcal[['protein', 'fat', 'carbohydrates', 'kcal']].sum()
        col1, col2, col3, col4 = st.columns(4)
        col1.metric('Protein:', f'{totals["protein"]} g')
        col2.metric('Fat:', f'{totals["fat"]} g')
        col3.metric('Carbohydrates:', f'{totals["carbohydrates"]} g')
        col4.metric('kcal:', totals['kcal'])

with tab_profile:
    with Session(engine) as session:
        current_user = session.query(User).first()
        if current_user:
            st.subheader(f'Welcome, {current_user.name}!')
            col1, col2, col3 = st.columns(3)
            col1.metric('Your BMI:', current_user.bmi)
            col2.metric('Weight:', f"{current_user.weight} kg")
            col3.metric('Height:', f"{current_user.height} cm")
            if current_user.bmi < 18.5:
                st.info('Your BMI too low. Eat more!')
            elif 18.5 <= current_user.bmi < 25:
                st.success('Your BMI is good!')
            else: 
                st.warning('Your BMI too high!')

    st.subheader('Profile')
    user_name = st.text_input('Name', help="Enter your name")
    user_weight = st.number_input('Weight', min_value=1.0, help="Enter your weight in kilograms")
    user_height = st.number_input('Height', min_value=1, help="Enter your height in centimeters.")
    
    if st.button('Save profile'):
        with Session(engine) as session:
            user = session.query(User).first()
            temp_user = User(name=user_name, weight=user_weight, height=user_height, bmi=0)
            user_bmi = temp_user.calculate_bmi()
            if user:
                user.name = user_name
                user.weight = user_weight
                user.height = user_height
                user.bmi = user_bmi
            else:
                new_user = User(name=user_name, weight=user_weight, height=user_height, bmi=user_bmi)
                session.add(new_user)
            session.commit()
            st.success('User`s data has been updated')
            st.rerun()

    st.divider()
    st.subheader('Achievements')
    workouts_df = pd.read_sql_table("workouts", engine)
    if not workouts_df.empty:
        st.subheader('Personal Records')
        unique_ex = workouts_df['exercise'].unique()
        choosed_ex_2 = st.selectbox('Choose the exercise', unique_ex)
        filtered_df_2 = workouts_df[workouts_df['exercise'] == choosed_ex_2]
        if not filtered_df_2.empty:
            max_weight = filtered_df_2['weight'].max()
            st.metric('Your record weight is:', f'{max_weight} kg')
        else:
            st.text("No records for this exercise yet")
    else:   
        st.text('No exercises found')