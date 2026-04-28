import pytest
from datetime import date
from hypothesis import given, strategies as st
from main import Workout, Meal, User

class TestWorkout:

    def test_calculate_volume_basic(self):
        w = Workout(exercise_name="Bench Press", weight=100.0, reps=10, sets=3, workout_date=date(2026, 3, 29))
        assert w.calculate_volume() == 3000.0

    @given(weight=st.floats(min_value=0, max_value=500),
           reps=st.integers(min_value=1, max_value=100),
           sets=st.integers(min_value=1, max_value=20))
    
    def test_calculate_volume_hypothesis(self, weight, reps, sets):
        w = Workout(exercise_name="Test", weight=weight, reps=reps, sets=sets, workout_date=date(2026, 3, 29))
        assert w.calculate_volume() >= 0


class TestMeal:

    def test_calculate_calories_basic(self):
        m = Meal(name="Chicken", protein=24.0, fat=2.0, carbohydrates=0.0, weight=200.0, meal_date=date(2026, 3, 29))
        assert m.calculate_calories() == 228.0

    def test_calculate_macros_basic(self):
        m = Meal(name="Chicken", protein=24.0, fat=2.0, carbohydrates=0.0, weight=200.0, meal_date=date(2026, 3, 29))
        bts = m.calculate_macros()
        assert bts == [48.0, 4.0, 0.0]

    @given(protein=st.floats(min_value=0, max_value=100),
           carbohydrates=st.floats(min_value=0, max_value=100),
           fat=st.floats(min_value=0, max_value=100),
           weight=st.floats(min_value=1, max_value=2000))
    def test_calculate_calories_hypothesis(self, protein, carbohydrates, fat, weight):
        m = Meal(name="Test", protein=protein, carbohydrates=carbohydrates, fat=fat, weight=weight, meal_date=date(2026, 3, 29))
        assert m.calculate_calories() >= 0


class TestUser:

    def test_calculate_bmi_basic(self):
        u = User(name="Yevhenii", weight=80.0, height=191.0)
        assert u.calculate_bmi() == 21.9

    @given(weight=st.floats(min_value=30, max_value=300),
           height=st.floats(min_value=100, max_value=250))
    def test_calculate_bmi_hypothesis(self, weight, height):
        u = User(name="Test", weight=weight, height=height)
        assert u.calculate_bmi() > 0