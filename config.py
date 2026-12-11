
import os
from dotenv import load_dotenv

# Load environment variables from the local .env file
load_dotenv()


class Config:
    APP_NAME = os.getenv("APP_NAME", "Face Attend")

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-only-change-this-key"
    )

    DATABASE_PATH = os.getenv(
        "DATABASE_PATH",
        "data/attendance.db"
    )

    FACE_IMAGE_SIZE = int(
        os.getenv("FACE_IMAGE_SIZE", "200")
    )

    FACE_MATCH_THRESHOLD = float(
        os.getenv("FACE_MATCH_THRESHOLD", "65")
    )

    FACE_CONFIRMATION_COUNT = int(
        os.getenv("FACE_CONFIRMATION_COUNT", "2")
    )

    BASE_DIR = os.path.dirname(
        os.path.abspath(__file__)
    )

    DATA_DIR = os.path.join(BASE_DIR, "data")

    FACES_DIR = os.path.join(DATA_DIR, "faces")

    MODEL_PATH = os.path.join(
        DATA_DIR, "trainer.yml"
    )

    CASCADE_PATH = (
        __import__("cv2").data.haarcascades
        + "haarcascade_frontalface_default.xml"
    )


# Create local storage directories
os.makedirs(Config.DATA_DIR, exist_ok=True)
os.makedirs(Config.FACES_DIR, exist_ok=True)
