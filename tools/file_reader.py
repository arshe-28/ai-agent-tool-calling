from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def file_reader(filename: str):

    try:
        if not filename or not filename.strip():
            raise ValueError("Filename cannot be empty")

        file_path = (DATA_DIR / filename).resolve()

        if not file_path.is_relative_to(DATA_DIR.resolve()):
            raise ValueError("Access outside data directory is not allowed")

        if not file_path.exists():
            raise FileNotFoundError(f"File '{filename}' not found")

        if not file_path.is_file():
            raise ValueError("The provided path is not a file")

        content = file_path.read_text(encoding="utf-8")

        return {
            "success": True,
            "filename": filename,
            "content": content
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }