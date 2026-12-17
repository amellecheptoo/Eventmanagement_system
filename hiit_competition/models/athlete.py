"""
Athlete model for the HIIT Inter-Gym Competition System.
"""


class Athlete:
    """Represent an athlete participating in competitions."""

    def __init__(self, athlete_id, name, age, gender, gym_id):
        """Initialize athlete information."""
        self.athlete_id = athlete_id
        self.name = name
        self.age = age
        self.gender = gender
        self.gym_id = gym_id
        self.scores = []

    def update_details(self, name, age, gender):
        """Update athlete personal information."""
        self.name = name
        self.age = age
        self.gender = gender
        print("Athlete details updated successfully.")

    def add_score(self, score):
        """Add a competition score."""
        self.scores.append(score)
        print("Score added successfully.")

    def calculate_average_score(self):
        """Calculate the average competition score."""
        if len(self.scores) == 0:
            return 0

        return sum(self.scores) / len(self.scores)

    def display_athlete(self):
        """Display athlete information."""
        print("\nAthlete ID:", self.athlete_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Gym ID:", self.gym_id)
        print("Average Score:", self.calculate_average_score())

    def get_athlete_name(self):
        """Return the athlete's name."""
        return self.name