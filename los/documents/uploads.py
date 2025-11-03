"""Borrower document uploads.

Files are stored per application. Upload timestamps live only in object
storage metadata; nothing is written back to the Application, so there is no
queryable "documents last uploaded" date.
"""


def store_document(application_id: str, filename: str, content: bytes, storage) -> str:
    key = f"applications/{application_id}/documents/{filename}"
    storage.put(key, content)
    return key
