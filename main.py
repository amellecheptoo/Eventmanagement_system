"""
HIIT Inter-Gym Competition Management System

A simple application for managing fitness competitions
between different gyms.
"""

from hiit_competition.models.gym import Gym
from hiit_competition.models.athlete import Athlete
from hiit_competition.models.competition import Competition
from hiit_competition.models.team import Team
from hiit_competition.models.workout import Workout
from hiit_competition.models.score import Score
from hiit_competition.storage.json_repository import JSONRepository


# Application data
gyms = []
athletes = []
competitions = []
teams = []
workouts = []
scores = []

# JSON file storage
gym_repository = JSONRepository("gyms.json")
athlete_repository = JSONRepository("athletes.json")
competition_repository = JSONRepository("competitions.json")
team_repository = JSONRepository("teams.json")
workout_repository = JSONRepository("workouts.json")
score_repository = JSONRepository("scores.json")

def convert_to_dict(item):
    """Convert objects into data that can be stored in JSON."""
    if isinstance(item, list):
        return [convert_to_dict(value) for value in item]

    if isinstance(item, dict):
        return {
            key: convert_to_dict(value)
            for key, value in item.items()
        }

    if hasattr(item, "__dict__"):
        return {
            key: convert_to_dict(value)
            for key, value in item.__dict__.items()
        }

    return item


def save_all_data():
    """Save all application data into JSON files."""
    gym_repository.save_data(convert_to_dict(gyms))
    athlete_repository.save_data(convert_to_dict(athletes))
    competition_repository.save_data(convert_to_dict(competitions))
    team_repository.save_data(convert_to_dict(teams))
    workout_repository.save_data(convert_to_dict(workouts))
    score_repository.save_data(convert_to_dict(scores))

    print("All application data saved successfully.")

def load_all_data():
    """Load application data from JSON files."""

    global gyms, athletes, competitions
    global teams, workouts, scores

    gym_data = gym_repository.load_data()
    athlete_data = athlete_repository.load_data()
    competition_data = competition_repository.load_data()
    team_data = team_repository.load_data()
    workout_data = workout_repository.load_data()
    score_data = score_repository.load_data()

    gyms = [
        Gym(item["gym_id"], item["gym_name"],
            item["location"], item["contact"])
        for item in gym_data
    ]

    athletes = [
        Athlete(item["athlete_id"], item["name"],
                item["age"], item["gender"], item["gym_id"])
        for item in athlete_data
    ]

    competitions = [
        Competition(item["competition_id"], item["name"],
                    item["date"], item["venue"])
        for item in competition_data
    ]

    teams = [
        Team(item["team_id"], item["team_name"], item["gym_name"])
        for item in team_data
    ]

    workouts = [
        Workout(item["workout_id"], item["name"],
                item["description"], item["duration"])
        for item in workout_data
    ]

    scores = [
        Score(item["score_id"], item["athlete_id"],
              item["competition_id"], item["points"])
        for item in score_data
    ]

    # Reconnect athletes to their gyms.
    for athlete in athletes:
        for gym in gyms:
            if athlete.gym_id == gym.gym_id:
                gym.add_athlete(athlete)

    print("Application data loaded successfully.")



def display_menu():
    """Display the main application menu."""

    print("\n========================================")
    print("   HIIT INTER-GYM COMPETITION SYSTEM")
    print("========================================")
    print("1. Manage Gyms")
    print("2. Manage Athletes")
    print("3. Manage Competitions")
    print("4. Manage Teams")
    print("5. Manage Workouts")
    print("6. View Results")
    print("7. Record Scores")
    print("8. Exit")
    print("9. Load Sample Data")
    print("========================================")


def manage_gyms():
    """Register and display gyms."""

    print("\n--- GYM MANAGEMENT ---")

    name = input("Enter gym name: ")
    location = input("Enter gym location: ")
    contact = input("Enter gym contact: ")

    gym = Gym(len(gyms) + 1, name, location, contact)
    gyms.append(gym)

    print("\nGym registered successfully!")
    gym.display_gym()


def manage_athletes():
    """Register athletes and assign them to gyms."""

    print("\n--- ATHLETE MANAGEMENT ---")

    if not gyms:
        print("Please register a gym first.")
        return

    name = input("Enter athlete name: ")
    age = int(input("Enter athlete age: "))
    gender = input("Enter athlete gender: ")

    print("\nAvailable Gyms:")

    for gym in gyms:
        print(gym.gym_id, "-", gym.gym_name)

    gym_id = int(input("Enter gym ID: "))

    selected_gym = next(
        (gym for gym in gyms if gym.gym_id == gym_id),
        None
    )

    if selected_gym is None:
        print("Gym not found.")
        return

    athlete = Athlete(
        len(athletes) + 1,
        name,
        age,
        gender,
        gym_id
    )

    athletes.append(athlete)
    selected_gym.add_athlete(athlete)

    print("\nAthlete registered successfully!")
    athlete.display_athlete()


def manage_competitions():
    """Create and display competitions."""

    print("\n--- COMPETITION MANAGEMENT ---")

    name = input("Enter competition name: ")
    date = input("Enter competition date: ")
    venue = input("Enter competition venue: ")

    competition = Competition(
        len(competitions) + 1,
        name,
        date,
        venue
    )

    competitions.append(competition)

    print("\nCompetition created successfully!")
    competition.display_competition()


def manage_teams():
    """Create and display competition teams."""

    print("\n--- TEAM MANAGEMENT ---")

    team_name = input("Enter team name: ")
    gym_name = input("Enter gym name: ")

    team = Team(
        len(teams) + 1,
        team_name,
        gym_name
    )

    teams.append(team)

    print("\nTeam created successfully!")
    team.display_team()


def manage_workouts():
    """Create and display competition workouts."""

    print("\n--- WORKOUT MANAGEMENT ---")

    name = input("Enter workout name: ")
    description = input("Enter workout description: ")
    duration = int(input("Enter duration in minutes: "))

    workout = Workout(
        len(workouts) + 1,
        name,
        description,
        duration
    )

    workouts.append(workout)

    print("\nWorkout created successfully!")
    workout.display_workout()


def record_score():
    """Record scores for athletes in competitions."""

    print("\n--- RECORD COMPETITION SCORE ---")

    if not athletes:
        print("Please register an athlete first.")
        return

    if not competitions:
        print("Please create a competition first.")
        return

    print("\nRegistered Athletes:")

    for athlete in athletes:
        print(athlete.athlete_id, "-", athlete.name)

    athlete_id = int(input("Enter athlete ID: "))

    selected_athlete = next(
        (a for a in athletes if a.athlete_id == athlete_id),
        None
    )

    if selected_athlete is None:
        print("Athlete not found.")
        return

    print("\nAvailable Competitions:")

    for competition in competitions:
        print(
            competition.competition_id,
            "-",
            competition.name
        )

    competition_id = int(input("Enter competition ID: "))

    selected_competition = next(
        (
            c for c in competitions
            if c.competition_id == competition_id
        ),
        None
    )

    if selected_competition is None:
        print("Competition not found.")
        return

    points = int(input("Enter points awarded: "))

    score = Score(
        len(scores) + 1,
        athlete_id,
        competition_id,
        points
    )

    scores.append(score)
    selected_athlete.add_score(points)

    print("\nScore recorded successfully!")
    score.display_score()


def view_results():
    """Display recorded competition results."""

    print("\n--- COMPETITION RESULTS ---")

    if not scores:
        print("No results have been recorded yet.")
        return

    for score in scores:
        athlete = next(
            (a for a in athletes if a.athlete_id == score.athlete_id),
            None
        )

        if athlete:
            score.display_score(athlete.name)
        else:
            score.display_score()


def load_sample_data():
    """Load sample athletes and competition scores."""

    print("\n--- LOADING SAMPLE DATA ---")

    if not gyms:
        gym = Gym(
            1,
            "Genesis Gym",
            "Berlin",
            "123456789"
        )
        gyms.append(gym)

    gym_id = gyms[0].gym_id

    if not competitions:
        competition = Competition(
            1,
            "Berlin HIIT Challenge",
            "20 December 2026",
            gyms[0].gym_name
        )
        competitions.append(competition)

    competition_id = competitions[0].competition_id

    sample_athletes = [
        ("Amelle Tarus", 20, "Female"),
        ("Sarah Mwangi", 22, "Female"),
        ("Brian Otieno", 24, "Male"),
        ("Kevin Kamau", 21, "Male"),
        ("Grace Wanjiku", 23, "Female"),
        ("Daniel Kiptoo", 25, "Male"),
        ("Faith Achieng", 20, "Female"),
        ("David Mutua", 26, "Male"),
        ("Sharon Njeri", 22, "Female"),
        ("Michael Kibet", 24, "Male")
    ]

    sample_scores = [
        95, 88, 92, 85, 90,
        87, 94, 82, 89, 96
    ]

    for details, points in zip(
        sample_athletes,
        sample_scores
    ):

        name, age, gender = details

        existing_athlete = next(
            (a for a in athletes if a.name == name),
            None
        )

        if existing_athlete is None:
            athlete = Athlete(
                len(athletes) + 1,
                name,
                age,
                gender,
                gym_id
            )

            athletes.append(athlete)
            gyms[0].add_athlete(athlete)

        else:
            athlete = existing_athlete

        existing_score = any(
            s.athlete_id == athlete.athlete_id
            and s.competition_id == competition_id
            for s in scores
        )

        if not existing_score:
            score = Score(
                len(scores) + 1,
                athlete.athlete_id,
                competition_id,
                points
            )

            scores.append(score)
            athlete.add_score(points)

    print("\nSample data loaded successfully!")
    print("Total gyms:", len(gyms))
    print("Total athletes:", len(athletes))
    print("Total competitions:", len(competitions))
    print("Total scores:", len(scores))


def main():
    """Run the main application."""
    load_all_data()

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-9): ")

            if choice == "1":
                manage_gyms()

            elif choice == "2":
                manage_athletes()

            elif choice == "3":
                manage_competitions()

            elif choice == "4":
                manage_teams()

            elif choice == "5":
                manage_workouts()

            elif choice == "6":
                view_results()

            elif choice == "7":
                record_score()

            elif choice == "8":
                save_all_data()
                print("Thank you for using the HIIT system!")
                break

            elif choice == "9":
                load_sample_data()

            else:
                print("Invalid choice. Please select 1-9.")

        except ValueError:
            print("Invalid input. Please enter the correct information.")

        except Exception as error:
            print("An error occurred:", error)


if __name__ == "__main__":
    main()