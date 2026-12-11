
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

        if os.path.exists(Config.MODEL_PATH):
            self.recognizer.read(Config.MODEL_PATH)
            self.model_trained = True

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

    def train_model(self):
        face_images = []
        labels = []

        label_file = os.path.join(
            Config.DATA_DIR,
            "labels.txt"
        )

        if not os.path.exists(label_file):
            return False, "No registered face samples found."

        with open(label_file, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            parts = line.strip().split(",")

            if len(parts) != 2:
                continue

            student_id = int(parts[0])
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
            np.array(labels)
        )

        self.recognizer.save(Config.MODEL_PATH)
        self.model_trained = True

        return True, "Face recognition model trained successfully."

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
