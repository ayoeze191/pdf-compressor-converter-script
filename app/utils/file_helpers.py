import os
import uuid


def allowed_file(filename: str, allowed_extensions: set) -> bool:
    """Check if the uploaded file has an allowed extension."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in allowed_extensions
    )


def generate_unique_filename(original_filename: str, extension: str) -> str:
    """Generate a unique filename to avoid overwriting existing files."""
    unique_id = uuid.uuid4().hex
    base_name = os.path.splitext(original_filename)[0]
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in base_name)
    return f"{safe_name}_{unique_id}.{extension}"


def cleanup_file(filepath: str) -> None:
    """Silently delete a file if it exists."""
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
    except OSError:
        pass