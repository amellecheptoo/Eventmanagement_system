"""
Registration model for the HIIT Inter-Gym Competition System.
"""


class Registration:
    """Manage team registrations for competitions."""

    def __init__(self, registration_id, team_id, competition_id, date):
        self.registration_id = registration_id
        self.team_id = team_id
        self.competition_id = competition_id
        self.date = date
        self.status = "Registered"

    def update_status(self, status):
        """Update registration status."""
        self.status = status
        print("Registration status updated.")

    def cancel_registration(self):
        """Cancel a team registration."""
        self.status = "Cancelled"
        print("Registration cancelled.")

    def display_registration(self):
        """Display registration information."""
        print("\nRegistration ID:", self.registration_id)
        print("Team ID:", self.team_id)
        print("Competition ID:", self.competition_id)
        print("Date:", self.date)
        print("Status:", self.status)

    def is_active(self):
        """Check whether registration is active."""
        return self.status == "Registered"