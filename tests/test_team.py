from hiit_competition.models.team import Team


def test_team_creation():
    """Test creating a team."""
    team = Team(1, "Team Alpha", "Genesis Gym")

    assert team.team_id == 1
    assert team.team_name == "Team Alpha"
    assert team.gym_name == "Genesis Gym"
    assert team.total_score == 0


def test_team_size():
    """Test the number of team members."""
    team = Team(1, "Team Alpha", "Genesis Gym")

    team.add_member("Amelle")
    team.add_member("Sarah")

    assert team.get_team_size() == 2


def test_add_score():
    """Test updating the team score."""
    team = Team(1, "Team Alpha", "Genesis Gym")

    team.add_score(10)

    assert team.total_score == 10