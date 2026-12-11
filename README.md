
# Face Attend
### Smart Attendance Management System Using Face Recognition

Face Attend is a web-based smart attendance management system developed using Python, Flask, OpenCV and SQLite. The system aims to simplify the traditional attendance process by using face detection and recognition to identify registered students and record their attendance automatically.

The project provides a centralized dashboard where student information, face registration, live attendance, attendance history and reports can be managed through a simple web interface.

---

## Table of Contents

1. [Project Overview](#-project-overview)
2. [Problem Statement](#-problem-statement)
3. [Project Objectives](#-project-objectives)
4. [Key Features](#-key-features)
5. [Technology Stack](#-technology-stack)
6. [System Architecture](#-system-architecture)
7. [Project Structure](#-project-structure)
8. [Installation and Setup](#-installation-and-setup)
9. [How to Run the Project](#-how-to-run-the-project)
10. [How to Use Face Attend](#-how-to-use-face-attend)
11. [Database Design](#-database-design)
12. [Face Recognition Workflow](#-face-recognition-workflow)
13. [Testing](#-testing)
14. [Limitations](#-limitations)
15. [Future Scope](#-future-scope)
16. [Privacy and Security](#-privacy-and-security)
17. [Contributors](#-contributors)
18. [License](#-license)

---

## 📌 Project Overview

Face Attend is designed to provide a digital alternative to manual attendance recording.

Traditional attendance systems often require teachers to call out student names or maintain physical attendance registers. These methods can consume classroom time and may lead to manual errors.

Face Attend uses OpenCV-based face detection and Local Binary Patterns Histograms (LBPH) recognition to identify registered students from camera images.

Once a registered student is recognised, the application records their attendance in an SQLite database.

The system also provides a dashboard to view attendance statistics, manage student information and review attendance records.

---

## 🎯 Problem Statement

Traditional attendance management systems rely heavily on manual processes, which can be time-consuming and difficult to manage for large groups of students.

Maintaining physical attendance registers also creates challenges in storing, searching, updating and analysing attendance records.

There is a need for a simple and automated attendance management solution that can reduce repetitive manual work and provide organised attendance records.

Face Attend addresses this problem through a web-based system that uses face recognition to assist in student identification and attendance recording.

---

## 🎯 Project Objectives

- Develop a web-based attendance management system.
- Implement face detection and recognition using OpenCV.
- Provide student registration and face-sample management.
- Automate attendance recording for recognised students.
- Prevent duplicate attendance entries on the same day.
- Maintain attendance records using SQLite.
- Generate attendance summaries and downloadable CSV reports.
- Provide a simple and user-friendly dashboard.

---

## ✨ Key Features

### 1. Dashboard

- Displays the total number of registered students.
- Shows the number of students present today.
- Displays the attendance rate.
- Provides a recent attendance overview.

### 2. Student Management

- Register students with their name, roll number, department and email.
- View registered student records.
- Search student information.
- Delete student records.

### 3. Face Registration

- Access the browser camera.
- Capture student face samples with consent.
- Detect faces using OpenCV Haar Cascade.
- Save processed face samples locally.
- Associate face samples with student database IDs.

### 4. Live Attendance

- Access the camera through the web interface.
- Capture a camera image for recognition.
- Identify registered faces using the trained LBPH model.
- Reject faces that do not meet the configured matching threshold.
- Record attendance for recognised students.

### 5. Attendance History

- View recorded attendance.
- Display student names and roll numbers.
- View attendance dates and times.
- Search attendance records.

### 6. Reports and Export

- View monthly attendance totals.
- Export attendance records as CSV files.
- Organise attendance information for further analysis.

---

## 🛠 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| OpenCV | Face detection and recognition |
| Haar Cascade | Face detection |
| LBPH | Face recognition algorithm |
| NumPy | Numerical operations and image processing |
| SQLite | Database management |
| HTML5 | Webpage structure |
| CSS3 | Website styling |
| JavaScript | Camera interaction and frontend functionality |
| CSV | Attendance report export |

---

## 🏗 System Architecture

The application follows a modular architecture.

```text
             USER
               |
               v
       WEB APPLICATION
          (Flask)
               |
       -----------------
       |               |
       v               v
 STUDENT MODULE   ATTENDANCE MODULE
       |               |
       v               v
 FACE CAPTURE     FACE RECOGNITION
       |               |
       v               v
 FACE SAMPLES     LBPH MODEL
       |               |
       v               v
       ------- DATABASE -------
                 |
                 v
          SQLITE DATABASE
                 |
       ---------------------
       |                   |
       v                   v
  DASHBOARD             REPORTS
       |
       v
  CSV EXPORT
```

### Architecture Components

- **Frontend:** Provides the dashboard, forms, camera interface and reports.
- **Flask Backend:** Handles requests, student registration and attendance operations.
- **Face Engine:** Performs face detection, sample storage, model training and recognition.
- **Database:** Stores student information and attendance records.
- **Reporting Module:** Displays attendance history and exports CSV files.

---

## 📁 Project Structure

```text
Face-Attend/
│
├── app.py
├── database.py
├── face_engine.py
├── attendance_service.py
├── config.py
│
├── requirements.txt
├── .gitignore
├── .env.example
├── .env
├── README.md
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── students.html
│   ├── live.html
│   ├── face_capture.html
│   ├── history.html
│   └── reports.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       ├── app.js
│       ├── camera.js
│       └── face-capture.js
│
└── data/
    ├── attendance.db
    ├── labels.txt
    ├── trainer.yml
    └── faces/
```

**Note:** The `.env` file and `data/` directory are created locally and are excluded from the public repository through `.gitignore`. The listing above illustrates the local runtime structure, not files that should all be committed.

---

## ⚙ Installation and Setup

### Prerequisites

Before running the application, install:

- Python 3.10 or a compatible newer version.
- Visual Studio Code (recommended).
- Google Chrome or another modern browser.
- A working webcam.
- Git (optional, for cloning the repository).

### Step 1: Download the Repository

Download or clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Face-Attend.git
```

Replace `YOUR-USERNAME` with your GitHub username.

Open the project folder in Visual Studio Code.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a local `.env` file in the root project directory.

Example configuration:

```env
APP_NAME=Face Attend
FLASK_ENV=development
SECRET_KEY=change-this-local-secret
DATABASE_PATH=data/attendance.db
FACE_IMAGE_SIZE=200
FACE_MATCH_THRESHOLD=65
FACE_CONFIRMATION_COUNT=2
```

Do not upload this file to a public repository.

---

## 🚀 How to Run the Project

After installing the dependencies and configuring the environment:

Run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The Face Attend dashboard should now be accessible.

**Note:** The built-in Flask development server is intended for local development and academic demonstration, not public production deployment.

---

## 🖥 How to Use Face Attend

### Step 1: Open the Dashboard

Visit the local application address to access the main dashboard.

### Step 2: Register a Student

Navigate to the Students section and enter:

- Student Name
- Roll Number
- Department
- Email

Click the Register Student button.

### Step 3: Register the Student's Face

- Select Register Face for the student.
- Start the camera.
- Obtain the student's informed consent.
- Capture clear face samples.
- Check the sample-saving confirmation.

### Step 4: Train the Recognition Model

Navigate to the Students section and select Train Recognition Model.

The application uses the saved face samples to train the LBPH recognition model.

### Step 5: Mark Attendance

- Open Live Attendance.
- Start the camera.
- Allow camera access.
- Capture an image using Recognise Face.
- The system attempts to identify the registered student.
- If recognised, attendance is recorded.

### Step 6: View Attendance Records

Open Attendance History to review recorded attendance.

### Step 7: Generate Reports

Open Reports to view monthly attendance totals.

Use the CSV export option to download attendance records.

---

## 🗄 Database Design

Face Attend uses SQLite for local data storage.

### Students Table

| Field | Description |
|---|---|
| id | Unique student ID |
| name | Student name |
| roll_number | Unique student roll number |
| department | Student department |
| email | Student email |
| created_at | Registration timestamp |

### Attendance Table

| Field | Description |
|---|---|
| id | Unique attendance record ID |
| student_id | Associated student ID |
| attendance_date | Attendance date |
| attendance_time | Attendance time |
| status | Attendance status |

### Database Relationship

One student can have multiple attendance records across different dates.

The attendance table uses a foreign key to associate each attendance record with a student.

A unique constraint on student ID and attendance date prevents multiple attendance records for the same student on the same date.

---

## 🧠 Face Recognition Workflow

Face Attend uses the following process:

1. A student is registered in the application.
2. Face samples are captured using the browser camera.
3. OpenCV detects the face using Haar Cascade.
4. The detected face is converted to grayscale.
5. The face image is resized to the configured dimensions.
6. The processed sample is saved locally and associated with the student ID.
7. The LBPH recognizer is trained using the saved samples.
8. During attendance, a new camera image is processed.
9. The recognizer predicts the closest registered label.
10. The configured threshold determines whether the prediction is accepted.
11. If a registered student is identified, attendance is recorded in SQLite.

**Recognition note:** LBPH confidence is a distance-like matching measure, not a percentage probability. A lower value indicates a closer match. Recognition results depend on sample quality, lighting, camera conditions and threshold configuration.

---

## 🧪 Testing

The following functional tests can be performed:

| Test Case | Expected Result |
|---|---|
| Register a student | Student record is saved |
| Register duplicate roll number | Registration is rejected |
| Capture a valid face sample | Sample is saved |
| Capture without a detectable face | Error message is displayed |
| Train the model | Training result is displayed |
| Recognise a registered student | Matching student is identified |
| Submit an unknown face | Face is rejected when outside the configured threshold |
| Mark attendance twice on the same day | Duplicate attendance is prevented |
| Open attendance history | Stored records are displayed |
| Export attendance | CSV report is downloaded |

These are test scenarios, not claims that every test has already passed. Actual results should be recorded after execution.

---

## ⚠ Limitations

- Recognition performance depends on image quality and lighting conditions.
- Haar Cascade may fail to detect some faces.
- LBPH recognition is sensitive to changes in facial appearance and camera conditions.
- The current implementation does not include liveness detection or advanced anti-spoofing.
- The application is designed as an academic prototype and does not provide production-grade biometric security.
- The system currently uses local SQLite storage.
- Model training must be repeated after adding new student face samples.
- The current sample-storage workflow requires additional cleanup when a student is deleted.

---

## 🔮 Future Scope

The project can be extended with:

- Improved face recognition models.
- Liveness detection and anti-spoofing.
- Role-based authentication for teachers and administrators.
- Cloud database integration.
- Automated attendance notifications.
- Advanced daily, weekly and monthly analytics.
- Improved student profile management.
- Attendance correction and approval workflows.
- Mobile-friendly application support.
- Better privacy controls and biometric data protection.

---

## 🔐 Privacy and Security

Face Attend processes biometric information, so privacy is important.

- Obtain informed consent before capturing face samples.
- Use the system only for its intended academic demonstration.
- Keep biometric samples and student records in local private storage.
- Do not upload face images, trained models, databases or private environment files to a public GitHub repository.
- Restrict access to the computer and stored data.
- Delete biometric samples when they are no longer needed.
- Do not use recognition output as the sole basis for high-stakes decisions.

---

## 👨‍💻 Contributors

**Project: Face Attend**

Developed as a second-year B.Tech Computer Science and Engineering mini project.

| Team Member |
|---|
| Ananya Vardhan |
| Anaya Bansal |
| Aanchal |
| Akanksha Verma |

**Institute:** Meerut Institute of Engineering and Technology

**Academic Session:** 2026–2027

**Project Guide:** Ms. Himani Chaudhary

---

## 📄 License

This project is distributed under the MIT License.

See the `LICENSE` file for details.

---

## ⭐ Acknowledgements

We would like to express our gratitude to our project guide, faculty members and institute for their guidance and support throughout the development of this project.

We also acknowledge the developers and communities behind Python, Flask, OpenCV and SQLite for providing the technologies used in this project.

---

**Face Attend — Making Attendance Management Smarter and Simpler.**
