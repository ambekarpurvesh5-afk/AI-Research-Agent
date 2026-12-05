from datetime import datetime, timezone

#Temproary Storage for research finding
resarch_notes = []

def save_notes(text, source, title="", topic=""):
    if not text or not text.strip():
        raise ValueError("Content of note cannot be empty.")
    if not source or not source.startswith(("http://","https://")):
        raise ValueError("A valid source URL is required.")
    notes = {
        "id":len(resarch_notes)+1,
        "topic":topic,
        "title":title,
        "finding":text,
        "source":source,
        "created_at":datetime.now(timezone.utc).isoformat()
    }
    resarch_notes.append(notes)
    return notes

def get_notes():
    return resarch_notes.copy()

def clear_notes():
    resarch_notes.clear()