import os
from datetime import datetime


class FirebaseAuthService:
    def __init__(self):
        self._users = {}

    def signup(self, full_name, email, password):
        if not full_name or not email or not password:
            raise ValueError("Please provide a full name, email, and password.")
        if email in self._users:
            raise ValueError("An account with this email already exists.")
        user = {
            "uid": f"demo-{len(self._users) + 1}",
            "name": full_name,
            "email": email,
            "created_at": datetime.utcnow().isoformat(),
        }
        self._users[email] = {"user": user, "password": password}
        return user

    def login(self, email, password):
        record = self._users.get(email)
        if not record or record["password"] != password:
            raise ValueError("Invalid email or password.")
        return record["user"]
