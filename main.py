import os
from sqlalchemy import create_engine, Column, Integer, Float, String, Date
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Workout(Base):
    """Class representing a single gym workout session."""
    __tablename__ = "workouts"
    id = Column(Integer, primary_key=True, autoincrement=True)
    exercise = Column(String, nullable=False)
    weight = Column(Float, nullable=False)
    reps = Column(Integer, nullable=False)
    sets = Column(Integer, nullable=False)
    date = Column(Date, nullable=False)

    def calculate_volume(self) -> float:
        """Calculate the total volume of the exercise."""
        volume = self.weight * self.reps * self.sets
        return volume

class Meal(Base):
    """Class representing a single meal or food item."""
    __tablename__ = "meals"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    protein = Column(Float, nullable=False)
    fat = Column(Float, nullable=False)
    carbohydrates = Column(Float, nullable=False)
    weight = Column(Float, nullable=False)
    date = Column(Date, nullable=False)
    kcal = Column(Float, nullable=False)

    def calculate_calories(self) -> float:
        """Calculate total calories based on macronutrients and weight."""
        calories = (self.protein * 4 + self.fat * 9 + self.carbohydrates * 4) * self.weight / 100
        return round(calories, 0)

    def calculate_macros(self) -> list[float]:
        """Calculate absolute values of macronutrients based on the meal's weight."""
        macros = [self.protein, self.fat, self.carbohydrates]
        calculated_macros = [round(i * self.weight / 100, 1) for i in macros]
        return calculated_macros

class User(Base):
    """Class representing the user of the fitness tracker."""
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    weight = Column(Float, nullable=False)
    height = Column(Integer, nullable=False)
    bmi = Column(Float, nullable=False)

    def calculate_bmi(self) -> float:
        """Calculate the Body Mass Index (BMI)."""
        bmi = self.weight / (self.height / 100) ** 2
        return round(bmi, 1)

class ExerciseList(Base):
    """Class representing the list of exerceses."""
    __tablename__ = "exercises"
    id = Column(Integer, primary_key=True, autoincrement=True)
    exercise = Column(String, nullable=False)

def init_db():
    """Initializes the database and creates tables if they don't exist."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(current_dir, "fitness_tracker.db")
    engine = create_engine(f"sqlite:///{db_path}", echo=False)
    Base.metadata.create_all(engine)
    return engine
