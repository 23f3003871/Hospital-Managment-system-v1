# Hospital Management System (Flask + SQLAlchemy)

**Author:** Umra Irshad  
**Email:** <UMRA IRSHAD@ds.study.iitm.ac.in>  
**Status:** Active  

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![DB](https://img.shields.io/badge/Database-SQLAlchemy%20%7C%20SQLite-lightgrey)

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Technologies & Libraries](#technologies--libraries)
4. [Architecture & Project Structure](#architecture--project-structure)
5. [Database Schema](#database-schema-summary)
6. [API Endpoints](#api-endpoints-summary)
7. [Setup & Installation](#setup--installation)
8. [Running the App](#running-the-app)
9. [Sample Usage](#sample-usage)
10. [AI/LLM Declaration](#aillm-declaration)
11. [Video Demo](#video-demo)
12. [Contributing](#contributing)
13. [License](#license)

---

## Project Overview
A web-based **Hospital Management System** designed to facilitate the interaction between Users (Admin/Doctor/Patient) and hospital resources. It manages Departments, Doctors, Patients, Appointments, and Treatments. The system provides role-based access control and fundamental CRUD operations to streamline hospital workflows.

---

## Features
* **Role-based login:** Secure authentication for Admins, Doctors, and Patients.
* **Admin Panel:** Manage hospital departments and register doctors.
* **Doctor Portal:** View assigned appointments and administer treatments (add diagnosis, prescriptions, and notes).
* **Patient Portal:** Book new appointments and view appointment history.
* **Appointment Management:** Status tracking (Booked / Cancelled / Completed).
* **UI/UX:** Simple, responsive user interface using Jinja2 templates, Bootstrap, and custom CSS.

---

## Technologies & Libraries
* **Language:** Python 3.x
* **Web Framework:** Flask
* **ORM:** Flask-SQLAlchemy
* **Security:** Werkzeug (Password hashing)
* **Templating:** Jinja2
* **Database:** SQLite (Default), adaptable to MySQL
* **Optional:** Flask-Migrate (Migrations), Flask-Login (Session management), Bootstrap (Frontend)

---

## Architecture & Project Structure
```text
hms/
├─ app.py                  # Flask app entry point + route registration
├─ models.py               # SQLAlchemy models (Admin, Department, Doctor, Patient, Appointment, Treatment)
├─ templates/              # Jinja2 templates
│  ├─ add_new_doctor.html
│  ├─ login.html
│  ├─ admin/
│  ├─ doctor/
│  └─ patient/
|  ├─ appoint_history/
│  ├─ availability/
│  ├─ department/
│  ├─ edit_doctor/
│  └─ edit_patient/
|  ├─ patient_history/
│  ├─ patient_update/
│  ├─ Register/
│  ├─ search_results/
│  └─ view_details/
├─ static/                 # CSS, JS, Images
├─ db/                     # SQLite database file location
├─ requirements.txt        # Python dependencies
└─ README.md               # Project documentation

Database Schema (Summary)TableColumns (Brief)adminsid (PK), username (Unique), password_hashdepartmentsid (PK), name, description, doctors_registereddoctorsid (PK), name, specialization, department_id (FK), contact, pass_Dpatientsid (PK), name, age, gender, contact, pass_Pappointmentsid (PK), patient_id (FK), doctor_id (FK), date, time, statustreatmentsid (PK), appointment_id (FK), diagnosis, prescription, notesAPI Endpoints (Summary)AuthenticationGET / — Login / Home PagePOST /register — Register user (Role-aware)POST /login — Authenticate userAdminGET /admin/departments — View all departmentsPOST /admin/add-department — Add a new departmentGET /admin/doctors — View all doctorsPOST /admin/add-doctor — Register a new doctorDoctorGET /doctor/appointments — View doctor’s appointment listPOST /doctor/treatment/<int:appoint_id> — Add treatment info (Diagnosis/Prescription)PatientGET /patient/book/<doctor_id> — Book appointment formPOST /patient/book — Submit appointment bookingGET /cancel/<int:appoint_id> — Cancel appointmentSetup & Installation1. Clone the repositoryBashgit clone [https://github.com/](https://github.com/)<your-username>/hospital-management.git
cd hospital-management

2. Create & Activate Virtual EnvironmentBash# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate

3. Install DependenciesBashpip install -r requirements.txt

4. ConfigurationCreate a .env file or configure variables in app.py:Code snippetFLASK_APP=app.py

FLASK_ENV=development
DATABASE_URL=sqlite:///db/hms.db
SECRET_KEY=your_secret_key_here

5. Initialize DatabaseOpen your Python shell to create tables:Pythonpython
>>> from app import db, app
>>> with app.app_context():
...     db.create_all()
...     exit()

(Optional) If using Flask-Migrate:Bashflask db init

flask db migrate -m "Initial migration"
flask db upgrade
Running the AppBash# Windows
set FLASK_APP=app.py
set FLASK_ENV=development
flask run

# macOS / Linux
export FLASK_APP=app.py
export FLASK_ENV=development
flask run

# Alternative

python app.py

Open your browser and navigate to: http://127.0.0.1:5000Sample Usage1. Cancelling an AppointmentFrontend (Jinja2):HTML<a class="btn btn-danger btn-sm" href="/cancel/{{ app.id }}">Cancel</a>
Backend (Flask Route):Python@app.route('/cancel/<int:appoint_id>')

def cancel_appointment(appoint_id):
    appoint = Appointment.query.get(appoint_id)
    if not appoint:
        flash("Appointment not found", "danger")
        return redirect(request.referrer or url_for('index'))

    appoint.status = "Cancelled"
    db.session.commit()
    flash("Appointment cancelled successfully", "success")
    return redirect(request.referrer or url_for('dashboard'))

2. Filtering Doctor AppointmentsHelper logic to filter patients and upcoming sessions:Pythondef 

doctor_appointments(doctor_id):
    patients_2 = []
    upcoming_appointment = []
    now = datetime.now()
    today_day = now.strftime("%d") 
    session = "am" if now.hour < 12 else "pm"
    
    for appt in Appointment.query.filter_by(doctor_id=doctor_id).all():
        if appt.patient_id == 11112222233: continue # Skip specific ID
        
        patient_ = Patient.query.get(appt.patient_id)
        if not patient_: continue
        
        # Parse date safely
        try:
            appt_day = appt.date.split('/')[0]
            appt_session = appt.time.split()[-1]
        except Exception:
            appt_day, appt_session = None, None

        if appt_day == today_day and appt_session == session:
            upcoming_appointment.append({...})

        patients_2.append({...})
    return patients_2, upcoming_appointment

AI/LLM DeclarationI used ChatGPT to assist in writing SQLAlchemy model definitions, generating sample API documentation, and improving variable naming consistency. The extent of AI/LLM usage was approximately 10–15%, limited to code suggestions and documentation formatting. All core implementation logic, debugging, testing, and proj1ect integration were completed manually.Video DemoWatch a short demo of the project here:Link to YouTube or Google Drive VideoContributingFork the repository.Create a feature branch (git checkout -b feature-name).Commit changes (git commit -m "Add feature").Push to the branch and open a Pull Request.Troubleshooting Tips:If you encounter NoneType errors, verify that foreign keys exist in the database.Ensure date formats match when comparing string dates.LicenseMIT License

### How to get a "Link for Download"

To get a downloadable link for your submission:

1.  **GitHub:** Create a repository on GitHub, push your code there, and copy the URL (e.g., `https://github.com/umrairshad/hms`).

2.  **Google Drive:** Zip your folder, upload it to Drive, right-click, select "Share," change access to "Anyone with the link," and copy that link.

**Which file would you like me to generate next?**
1.  `requirements.txt` (Ready to upload)
2.  `Procfile` (For Heroku deployment)
3.  `openapi.yaml` (API Documentation)
4.  `db_diagram.png` instructions (ER Diagram)
