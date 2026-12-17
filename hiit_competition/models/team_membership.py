class TeamMember:
    """Manage members belonging to competition teams."""

    def __init__(self, member_id, team_id, athlete_id, role):
        self.member_id = member_id
        self.team_id = team_id
        self.athlete_id = athlete_id
        self.role = role
        self.status = "Active"

    def update_role(self, role):
        """Update team member role."""
        self.role = role

    def change_team(self, team_id):
        """Move member to another team."""
        self.team_id = team_id

    def remove_member(self):
        """Deactivate team membership."""
        self.status = "Inactive"

    def display_member(self):
        """Display team member details."""
        print("\n--- Team Member ---")
        print("Member ID:", self.member_id)
        print("Team ID:", self.team_id)
        print("Athlete ID:", self.athlete_id)
        print("Role:", self.role)
        print("Status:", self.status)

    def get_status(self):
        """Return membership status."""
        return self.status