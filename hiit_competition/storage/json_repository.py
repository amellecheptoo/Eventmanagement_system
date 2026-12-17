import json
import os


class JSONRepository:
    """Store and retrieve project data using JSON files."""

    def __init__(self, file_path):
        self.file_path = file_path

    def save_data(self, data):
        """Save data into a JSON file."""
        try:
            with open(self.file_path, "w") as file:
                json.dump(data, file, indent=4)
            print("Data saved successfully.")

        except OSError:
            print("Error saving data.")

    def load_data(self):
        """Load data from a JSON file."""
        try:
            if not os.path.exists(self.file_path):
                return []

            with open(self.file_path, "r") as file:
                return json.load(file)

        except (OSError, json.JSONDecodeError):
            print("Error loading data.")
            return []