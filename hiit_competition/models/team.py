"""
Team model for the HIIT Inter-Gym Competition System.
"""


class Team:
    """Represent a team participating in a competition."""

    def __init__(self, team_id, team_name, gym_name):
        """Initialize team information."""
        self.team_id = team_id
        self.team_name = team_name
        self.gym_name = gym_name
        self.members = []
        self.total_score = 0

    def add_member(self, athlete_name):
        """Add an athlete to the team."""
        self.members.append(athlete_name)
        print(athlete_name, "has joined", self.team_name)

    def remove_member(self, athlete_name):
        """Remove an athlete from the team."""
        if athlete_name in self.members:
            self.members.remove(athlete_name)
            print(athlete_name, "has left the team.")
        else:
            print("Athlete not found.")

    def add_score(self, score):
        """Add points to the team's total score."""
        self.total_score += score
        print("Team score updated.")

    def display_team(self):
        """Display team information."""
        print("\nTeam ID:", self.team_id)
        print("Team Name:", self.team_name)
        print("Gym:", self.gym_name)
        print("Team Members:", self.members)
        print("Total Score:", self.total_score)

    def get_team_size(self):
        """Return the number of team members."""
        return len(self.members)