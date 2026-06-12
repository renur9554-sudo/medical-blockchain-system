import hashlib

def generate_hash(filepath):
    """Generate SHA256 hash of a file."""
    with open(filepath, "rb") as f:
        file_bytes = f.read()
        return hashlib.sha256(file_bytes).hexdigest()
