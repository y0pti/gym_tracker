from dataclasses import dataclass
from datetime import date

@dataclass
class Workout:
    """Class representing a single gym workout session."""
    exercise_name: str
    weight: float
    reps: int
    sets: int
    workout_date: date

    def calculate_volume(self) -> float:
        """Calculate the total volume of the exercise."""
        volume = self.weight * self.reps * self.sets
        return volume

@dataclass
class Meal:
    """Class representing a single meal or food item."""
    name: str
    protein: float
    fat: float
    carbohydrates: float
    weight: float
    meal_date: date

    def calculate_calories(self) -> float:
        """Calculate total calories based on macronutrients and weight."""
        calories = (self.protein * 4 + self.fat * 9 + self.carbohydrates * 4) * self.weight / 100
        return round (calories, 0)

    def calculate_macros(self) -> list[float]:
        """Calculate absolute values of macronutrients based on the meal's weight."""
        macros = [self.protein, self.fat, self.carbohydrates]
        calculated_macros = [round(i * self.weight / 100, 1) for i in macros]
        return calculated_macros

@dataclass
class User:
    """Class representing the user of the fitness tracker."""
    name: str
    weight: float
    height: int

    def calculate_bmi(self) -> float:
        """Calculate the Body Mass Index (BMI)."""
        bmi = self.weight / (self.height / 100) ** 2
        return round (bmi, 1)




