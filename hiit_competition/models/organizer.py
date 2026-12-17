class Organizer:
    """Manage HIIT competition organisers."""

    def __init__(self, organizer_id, name, email, phone):
        self.organizer_id = organizer_id
        self.name = name
        self.email = email
        self.phone = phone

    def update_details(self, email, phone):
        """Update organiser contact details."""
        self.email = email
        self.phone = phone

    def display_organizer(self):
        """Display organiser information."""
        print("\n--- Organizer Information ---")
        print("Organizer ID:", self.organizer_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)

    def get_name(self):
        """Return organiser name."""
        return self.name

    def update_email(self, email):
        """Update organiser email."""
        self.email = email
        print("Email updated successfully.")

    def update_phone(self, phone):
        """Update organiser phone number."""
        self.phone = phone
        print("Phone number updated successfully.")