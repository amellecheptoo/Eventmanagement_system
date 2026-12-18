"""
Score model for the HIIT Inter-Gym Competition System.
"""


class Score:
    """Manage scores awarded to athletes during competitions."""

    def __init__(self, score_id, athlete_id, competition_id, points):
        """Initialize score details."""
        self.score_id = score_id
        self.athlete_id = athlete_id
        self.competition_id = competition_id
        self.points = points

    def update_score(self, points):
        """Update an athlete's score."""
        self.points = points
        print("Score updated successfully.")

    def reset_score(self):
        """Reset the athlete's score to zero."""
        self.points = 0
        print("Score reset to zero.")

    def display_score(self, athlete_name=None):
        """Display score information."""
        print("\n--- Athlete Score ---")
        print("Score ID:", self.score_id)

        if athlete_name:
            print("Athlete Name:", athlete_name)
        else:
            print("Athlete ID:", self.athlete_id)

        print("Competition ID:", self.competition_id)
        print("Points:", self.points)

    def get_points(self):
        """Return the athlete's points."""
        return self.points