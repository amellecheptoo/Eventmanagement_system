class CompetitionWorkout:
    """Manage workouts assigned to competitions."""

    def __init__(self, competition_workout_id, competition_id,
                 workout_id, rounds):
        self.competition_workout_id = competition_workout_id
        self.competition_id = competition_id
        self.workout_id = workout_id
        self.rounds = rounds
        self.status = "Scheduled"

    def update_rounds(self, rounds):
        """Update the number of workout rounds."""
        self.rounds = rounds

    def update_status(self, status):
        """Update workout status."""
        self.status = status

    def display_details(self):
        """Display competition workout details."""
        print("\n--- Competition Workout ---")
        print("ID:", self.competition_workout_id)
        print("Competition ID:", self.competition_id)
        print("Workout ID:", self.workout_id)
        print("Rounds:", self.rounds)
        print("Status:", self.status)

    def get_rounds(self):
        """Return the number of rounds."""
        return self.rounds

    def get_status(self):
        """Return workout status."""
        return self.status 