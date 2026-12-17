"""
Gym model for the HIIT Inter-Gym Competition System.
"""


class Gym:
    """Represent a gym participating in competitions."""

    def __init__(self, gym_id, gym_name, location, contact):
        """Initialize gym information."""
        self.gym_id = gym_id
        self.gym_name = gym_name
        self.location = location
        self.contact = contact
        self.athletes = []

    def add_athlete(self, athlete_name):
        """Add an athlete to the gym."""
        self.athletes.append(athlete_name)
        print(athlete_name, "has been added to", self.gym_name)

    def remove_athlete(self, athlete_name):
        """Remove an athlete from the gym."""
        if athlete_name in self.athletes:
            self.athletes.remove(athlete_name)
            print(athlete_name, "has been removed.")
        else:
            print("Athlete not found.")

    def update_contact(self, new_contact):
        """Update the gym contact information."""
        self.contact = new_contact
        print("Gym contact updated successfully.")

    def display_gym(self):
        """Display gym information."""
        print("\nGym ID:", self.gym_id)
        print("Gym Name:", self.gym_name)
        print("Location:", self.location)
        print("Contact:", self.contact)
        print("Number of Athletes:", len(self.athletes))

    def get_athletes(self):
        """Return the list of registered athletes."""
        return self.athletes
    