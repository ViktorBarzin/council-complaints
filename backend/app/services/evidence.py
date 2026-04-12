import base64
import hashlib
from pathlib import Path

from app.config import settings


def store_photo(data_url: str) -> tuple[str, str]:
    header, _, encoded = data_url.partition(",")
    if ";base64" not in header or not encoded:
        raise ValueError("Unsupported photo payload")

    payload = base64.b64decode(encoded)
    digest = hashlib.sha256(payload).hexdigest()
    upload_dir = Path(settings.app_upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / f"{digest}.jpg"
    file_path.write_bytes(payload)
    return digest, str(file_path)
