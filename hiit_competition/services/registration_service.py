"""
Registration service for managing team registrations.
"""

from hiit_competition.models.registration import Registration


class RegistrationService:
    """Manage competition registrations."""

    def __init__(self):
        """Initialize the registration service."""
        self.registrations = []

    def create_registration(self, registration_id, team_id,
                            competition_id, date):
        """Create a new team registration."""
        registration = Registration(
            registration_id, team_id, competition_id, date
        )

        self.registrations.append(registration)
        print("Registration created successfully.")
        return registration

    def find_registration(self, registration_id):
        """Find a registration using its ID."""
        for registration in self.registrations:
            if registration.registration_id == registration_id:
                return registration

        return None

    def display_all_registrations(self):
        """Display all registrations."""
        if not self.registrations:
            print("No registrations available.")
        else:
            for registration in self.registrations:
                registration.display_registration()

    def cancel_registration(self, registration_id):
        """Cancel an existing registration."""
        registration = self.find_registration(registration_id)

        if registration:
            registration.cancel_registration()
        else:
            print("Registration not found.")