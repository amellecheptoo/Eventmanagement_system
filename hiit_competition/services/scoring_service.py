from hiit_competition.models.score import Score


class ScoringService:
    """Manage athlete scores during competitions."""

    def __init__(self):
        self.scores = []

    def create_score(self, score_id, athlete_id, competition_id, points):
        """Create and store a new score."""
        score = Score(score_id, athlete_id, competition_id, points)
        self.scores.append(score)
        print("Score created successfully.")

    def find_score(self, score_id):
        """Find a score using its ID."""
        for score in self.scores:
            if score.score_id == score_id:
                return score
        return None

    def display_all_scores(self):
        """Display all recorded scores."""
        if not self.scores:
            print("No scores available.")
        else:
            for score in self.scores:
                score.display_score()

    def update_score(self, score_id, points):
        """Update an existing score."""
        score = self.find_score(score_id)

        if score:
            score.update_score(points)
        else:
            print("Score not found.")