import pytest
from hypothesis import given, strategies as st
from main import Workout, Meal, User

class TestWorkout:

    def test_spocitej_objem_basic(self):
        w = Workout("Bench Press", 100.0, 10, 3, "2026-03-29")
        assert w.spocitej_objem() == 3000.0

    @given(vaha=st.floats(min_value=0, max_value=500),
           opakovani=st.integers(min_value=1, max_value=100),
           serie=st.integers(min_value=1, max_value=20))
    
    def test_spocitej_objem_hypothesis(self, vaha, opakovani, serie):
        w = Workout("Test", vaha, opakovani, serie, "2026-03-29")
        assert w.spocitej_objem() >= 0


class TestMeal:

    def test_spocitej_kalorie_basic(self):
        m = Meal("Chicken", 24.0, 0.0, 2.0, 200.0, "2026-03-29")
        assert m.spocitej_kalorie() == 228.0

    def test_spocitej_bts_basic(self):
        m = Meal("Chicken", 24.0, 0.0, 2.0, 200.0, "2026-03-29")
        bts = m.spocitej_bts()
        assert bts == [48.0, 4.0, 0.0]

    @given(bilkoviny=st.floats(min_value=0, max_value=100),
           sacharidy=st.floats(min_value=0, max_value=100),
           tuky=st.floats(min_value=0, max_value=100),
           hmotnost=st.floats(min_value=1, max_value=2000))
    def test_spocitej_kalorie_hypothesis(self, bilkoviny, sacharidy, tuky, hmotnost):
        m = Meal("Test", bilkoviny, sacharidy, tuky, hmotnost, "2026-03-29")
        assert m.spocitej_kalorie() >= 0


class TestUser:

    def test_spocitej_bmi_basic(self):
        u = User("Yevhenii", 80.0, 191.0)
        assert u.spocitej_bmi() == 21.9

    @given(vaha=st.floats(min_value=30, max_value=300),
           vyska=st.floats(min_value=100, max_value=250))
    def test_spocitej_bmi_hypothesis(self, vaha, vyska):
        u = User("Test", vaha, vyska)
        assert u.spocitej_bmi() > 0