"""
Workout model for the HIIT Inter-Gym Competition System.
"""


class Workout:
    """Represent a workout in a fitness competition."""

    def __init__(self, workout_id, name, description, duration):
        """Initialize workout information."""
        self.workout_id = workout_id
        self.name = name
        self.description = description
        self.duration = duration
        self.difficulty = "Medium"

    def update_workout(self, name, description, duration):
        """Update workout information."""
        self.name = name
        self.description = description
        self.duration = duration
        print("Workout updated successfully.")

    def set_difficulty(self, difficulty):
        """Set the workout difficulty."""
        self.difficulty = difficulty
        print("Workout difficulty updated.")

    def display_workout(self):
        """Display workout information."""
        print("\nWorkout ID:", self.workout_id)
        print("Workout Name:", self.name)
        print("Description:", self.description)
        print("Duration:", self.duration, "minutes")
        print("Difficulty:", self.difficulty)

    def get_duration(self):
        """Return workout duration."""
        return self.duration

    def get_workout_name(self):
        """Return workout name."""
        return self.name