"""
Competition model for the HIIT Inter-Gym Competition System.
"""


class Competition:
    """Represent a fitness competition between gyms."""

    def __init__(self, competition_id, name, date, venue):
        """Initialize competition information."""
        self.competition_id = competition_id
        self.name = name
        self.date = date
        self.venue = venue
        self.teams = []
        self.status = "Upcoming"

    def add_team(self, team_name):
        """Register a team for the competition."""
        self.teams.append(team_name)
        print(team_name, "has joined the competition.")

    def remove_team(self, team_name):
        """Remove a team from the competition."""
        if team_name in self.teams:
            self.teams.remove(team_name)
            print(team_name, "has been removed.")
        else:
            print("Team not found.")

    def update_status(self, new_status):
        """Update the competition status."""
        self.status = new_status
        print("Competition status updated.")

    def display_competition(self):
        """Display competition information."""
        print("\nCompetition ID:", self.competition_id)
        print("Competition Name:", self.name)
        print("Date:", self.date)
        print("Venue:", self.venue)
        print("Status:", self.status)
        print("Registered Teams:", len(self.teams))

    def get_teams(self):
        """Return all registered teams."""
        return self.teams
    