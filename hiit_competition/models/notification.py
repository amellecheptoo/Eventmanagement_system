class Notification:
    """Manage competition notifications."""

    def __init__(self, notification_id, recipient, message, date):
        self.notification_id = notification_id
        self.recipient = recipient
        self.message = message
        self.date = date
        self.status = "Unread"

    def send_notification(self):
        """Display notification message."""
        print("Notification sent to:", self.recipient)
        print("Message:", self.message)

    def mark_as_read(self):
        """Mark notification as read."""
        self.status = "Read"

    def display_notification(self):
        """Display notification details."""
        print("\n--- Notification ---")
        print("ID:", self.notification_id)
        print("Recipient:", self.recipient)
        print("Message:", self.message)
        print("Date:", self.date)
        print("Status:", self.status)

    def get_status(self):
        """Return notification status."""
        return self.status
    