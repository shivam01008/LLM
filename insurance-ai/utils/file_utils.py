import tempfile
from fastapi import UploadFile


async def save_temp_file(file: UploadFile) -> str:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        return tmp.name
