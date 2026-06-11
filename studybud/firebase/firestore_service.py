class FirestoreService:
    def __init__(self):
        self._docs = {}

    def save_user(self, user):
        self._docs.setdefault("users", {})[user["uid"]] = user
        return user

    def save_document(self, document):
        self._docs.setdefault("documents", {})[document["document_id"]] = document
        return document

    def save_generated_content(self, content):
        self._docs.setdefault("generated_content", {})[content["content_id"]] = content
        return content
