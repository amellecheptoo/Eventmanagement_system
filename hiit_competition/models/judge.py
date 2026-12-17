class Judge:
    """Manage judges participating in HIIT competitions."""

    def __init__(self, judge_id, name, contact, specialization):
        self.judge_id = judge_id
        self.name = name
        self.contact = contact
        self.specialization = specialization

    def update_details(self, contact, specialization):
        """Update judge contact and specialization."""
        self.contact = contact
        self.specialization = specialization
        print("Judge details updated successfully.")

    def display_judge(self):
        """Display judge information."""
        print("\n--- Judge Information ---")
        print("Judge ID:", self.judge_id)
        print("Name:", self.name)
        print("Contact:", self.contact)
        print("Specialization:", self.specialization)

    def get_name(self):
        """Return the judge's name."""
        return self.name

    def update_contact(self, contact):
        """Update the judge's contact."""
        self.contact = contact
        print("Contact updated successfully.")