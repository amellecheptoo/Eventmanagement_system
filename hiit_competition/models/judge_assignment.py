class JudgeAssignment:
    """Assign judges to competitions."""

    def __init__(self, assignment_id, judge_id, competition_id):
        self.assignment_id = assignment_id
        self.judge_id = judge_id
        self.competition_id = competition_id
        self.status = "Assigned"

    def update_judge(self, judge_id):
        """Change the assigned judge."""
        self.judge_id = judge_id

    def update_competition(self, competition_id):
        """Change the competition."""
        self.competition_id = competition_id

    def cancel_assignment(self):
        """Cancel the judge assignment."""
        self.status = "Cancelled"

    def display_assignment(self):
        """Display assignment details."""
        print("\n--- Judge Assignment ---")
        print("Assignment ID:", self.assignment_id)
        print("Judge ID:", self.judge_id)
        print("Competition ID:", self.competition_id)
        print("Status:", self.status)

    def get_status(self):
        """Return assignment status."""
        return self.status