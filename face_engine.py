
import os
import cv2
import numpy as np

from config import Config


class FaceEngine:

    def __init__(self):
        self.detector = cv2.CascadeClassifier(
            Config.CASCADE_PATH
        )

        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

        self.model_trained = False

        os.makedirs(Config.FACES_DIR, exist_ok=True)

        if os.path.exists(Config.MODEL_PATH):
            try:
                self.recognizer.read(Config.MODEL_PATH)
                self.model_trained = True
            except cv2.error:
                self.model_trained = False

    def detect_faces(self, image):
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        faces = self.detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(60, 60)
        )

        return gray, faces

    def save_face_sample(self, student_id, image):
        gray, faces = self.detect_faces(image)

        if len(faces) == 0:
            return False, "No face detected. Try again."

        if len(faces) > 1:
            return False, "Only one person should be in the frame."

        x, y, width, height = faces[0]

        face = gray[
            y:y + height,
            x:x + width
        ]

        face = cv2.resize(
            face,
            (
                Config.FACE_IMAGE_SIZE,
                Config.FACE_IMAGE_SIZE
            )
        )

        existing = [
            name for name in os.listdir(Config.FACES_DIR)
            if name.startswith(f"{student_id}_")
            and name.endswith(".jpg")
        ]

        sample_number = len(existing) + 1

        filename = f"{student_id}_{sample_number}.jpg"

        image_path = os.path.join(
            Config.FACES_DIR,
            filename
        )

        if not cv2.imwrite(image_path, face):
            return False, "Could not save face sample."

        label_file = os.path.join(
            Config.DATA_DIR,
            "labels.txt"
        )

        with open(
            label_file,
            "a",
            encoding="utf-8"
        ) as file:
            file.write(
                f"{student_id}\t{image_path}\n"
            )

        return True, f"Face sample {sample_number} saved."

    def train_model(self):
        face_images = []
        labels = []

        label_file = os.path.join(
            Config.DATA_DIR,
            "labels.txt"
        )

        if not os.path.exists(label_file):
            return False, "No registered face samples found."

        with open(
            label_file,
            "r",
            encoding="utf-8"
        ) as file:
            lines = file.readlines()

        for line in lines:
            parts = line.strip().split("\t", 1)

            if len(parts) != 2:
                continue

            try:
                student_id = int(parts[0])
            except ValueError:
                continue

            image_path = parts[1]

            if not os.path.exists(image_path):
                continue

            image = cv2.imread(
                image_path,
                cv2.IMREAD_GRAYSCALE
            )

            if image is None:
                continue

            face_images.append(image)
            labels.append(student_id)

        if not face_images:
            return False, "No valid face images available."

        self.recognizer.train(
            face_images,
            np.array(labels, dtype=np.int32)
        )

        os.makedirs(Config.DATA_DIR, exist_ok=True)

        self.recognizer.save(Config.MODEL_PATH)

        self.model_trained = True

        return True, (
            f"Model trained using {len(face_images)} face samples."
        )

    def recognise_face(self, image):
        if not self.model_trained:
            return None, "Face model has not been trained."

        gray, faces = self.detect_faces(image)

        if len(faces) == 0:
            return None, "No face detected."

        x, y, width, height = max(
            faces,
            key=lambda face: face[2] * face[3]
        )

        face_region = gray[
            y:y + height,
            x:x + width
        ]

        face_region = cv2.resize(
            face_region,
            (
                Config.FACE_IMAGE_SIZE,
                Config.FACE_IMAGE_SIZE
            )
        )

        label, confidence = self.recognizer.predict(
            face_region
        )

        if confidence > Config.FACE_MATCH_THRESHOLD:
            return None, "Unknown face."

        return int(label), "Face recognised."
