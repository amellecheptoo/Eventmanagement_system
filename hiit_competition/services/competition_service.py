"""
Service for managing HIIT competitions.
"""

from hiit_competition.models.competition import Competition


class CompetitionService:
    """Handle competition management operations."""

    def __init__(self):
        """Initialize the competition service."""
        self.competitions = []

    def create_competition(self, competition_id, name, date, venue):
        """Create and register a new competition."""
        competition = Competition(
            competition_id, name, date, venue
        )

        self.competitions.append(competition)
        print("Competition created successfully.")

        return competition

    def find_competition(self, competition_id):
        """Find a competition using its ID."""
        for competition in self.competitions:
            if competition.competition_id == competition_id:
                return competition

        return None

    def remove_competition(self, competition_id):
        """Remove a competition using its ID."""
        competition = self.find_competition(competition_id)

        if competition:
            self.competitions.remove(competition)
            print("Competition removed successfully.")
        else:
            print("Competition not found.")

    def display_all_competitions(self):
        """Display all registered competitions."""
        if not self.competitions:
            print("No competitions available.")
        else:
            for competition in self.competitions:
                competition.display_competition()

    def update_competition_status(self, competition_id, status):
        """Update the status of a competition."""
        competition = self.find_competition(competition_id)

        if competition:
            competition.update_status(status)
        else:
            print("Competition not found.")