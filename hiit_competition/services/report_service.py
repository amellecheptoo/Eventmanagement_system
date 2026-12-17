class ReportService:
    """Generate and manage competition reports."""

    def __init__(self):
        self.reports = []

    def generate_report(self, gyms, athletes, competitions, scores):
        """Generate a summary of competition activities."""
        report = {
            "Total Gyms": len(gyms),
            "Total Athletes": len(athletes),
            "Total Competitions": len(competitions),
            "Total Scores": len(scores)
        }

        self.reports.append(report)
        return report

    def display_report(self, report):
        """Display competition statistics."""
        print("\n--- COMPETITION REPORT ---")

        for key, value in report.items():
            print(f"{key}: {value}")

    def save_report(self, report, filename="competition_report.txt"):
        """Save the report to a text file."""
        try:
            with open(filename, "w") as file:
                for key, value in report.items():
                    file.write(f"{key}: {value}\n")

            print("Report saved successfully.")

        except OSError:
            print("Error saving report.")

    def display_all_reports(self):
        """Display all generated reports."""
        if not self.reports:
            print("No reports available.")
            return

        for report in self.reports:
            self.display_report(report)