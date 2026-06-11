import os

FIREBASE_CONFIG = {
    "project_id": os.getenv("FIREBASE_PROJECT_ID", "studybud-demo"),
    "api_key": os.getenv("FIREBASE_API_KEY", "demo-key"),
}
