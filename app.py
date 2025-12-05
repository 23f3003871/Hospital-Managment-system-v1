from flask import Flask,render_template,request
from flask import Flask, render_template, request, flash, redirect, url_for
from config import Config
from models import db, Admin, Department, Doctor, Patient, Appointment, Treatment
from sqlalchemy import or_

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)



# Admin page

@app.route('/search')
def search():
    query = request.args.get('q', '').strip()

    if query == "":
        return render_template("search_results.html",
                               query=query,
                               doctors=[],
                               patients=[],
                               departments=[]
                               )

    # Search Doctors by name or specialization
    doctors = Doctor.query.filter(
        or_(
            Doctor.name.ilike(f"%{query}%"),
            Doctor.specialization.ilike(f"%{query}%")
        )
    ).all()

    # Search Patients by name
    patients = Patient.query.filter(
        Patient.name.ilike(f"%{query}%")
    ).all()

    # Search Departments by name or description
    departments = Department.query.filter(
        or_(
            Department.name.ilike(f"%{query}%"),
            Department.description.ilike(f"%{query}%")
        )
    ).all()

    return render_template(
        "search_results.html",
        query=query,
        doctors=doctors,
        patients=patients,
        departments=departments
    )


@app.route('/create')
def create_entry():
    return render_template("add_new_doctor.html")

@app.route("/edit-doctor/<int:id>", methods=["GET", "POST"])
def edit_doctor(id):
    doctor = Doctor.query.filter_by(id = id).first()
    if request.method == "POST":
        doctor.name = request.form['name']
        doctor.specialization = request.form['specialization']
        doctor.pass_D = request.form['pass_D']
        doctor.contact = request.form['contact']
        db.session.commit()
        patient = Patient.query.all()
        doctor = Doctor.query.all()
        appointment = Appointment.query.all()
        return render_template("admin.html",patients=patient,doctors=doctor,appointments=appointment)

    return render_template("edit_doctor.html", doctor=doctor)

@app.route('/doctor/delete/<int:id>')
def delete_doctor(id):
    doctor = Doctor.query.filter_by(id=id).first()
    db.session.delete(doctor)
    db.session.commit()
    patient = Patient.query.all()
    doctor = Doctor.query.all()
    appointment = Appointment.query.all()
    return render_template("admin.html",patients=patient,doctors=doctor,appointments=appointment)


@app.route('/doctor/blacklist/<int:id>',methods=["GET", "POST"])
def blacklist_doctor(id):
    return f"Blacklist doctor {id}"

@app.route('/edit-patient/<int:id>',methods=["GET", "POST"])
def edit_patient(id):
    patient = Patient.query.filter_by(id = id).first()
    if request.method == "POST":
        patient.name = request.form['name']
        patient.age = request.form['age']
        patient.gender = request.form['gender']
        patient.contact = request.form['contact']
        db.session.commit()
        patient = Patient.query.all()
        doctor = Doctor.query.all()
        appointment = Appointment.query.all()
        return render_template("admin.html",patients=patient,doctors=doctor,appointments=appointment)

    return render_template("edit_patient.html", patient=patient)

@app.route('/patient/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.filter_by(id=id).first()
    db.session.delete(patient)
    db.session.commit()
    patient = Patient.query.all()
    doctor = Doctor.query.all()
    appointment = Appointment.query.all()
    return render_template("admin.html",patients=patient,doctors=doctor,appointments=appointment)

@app.route('/patient/blacklist/<int:id>')
def blacklist_patient(id):
    
    return f"Blacklist patient {id}"





# # Docter page 
@app.route("/submit-doctor-data", methods=["GET", "POST"])
def doctor_page():
    if request.method == "POST":
        
        name = request.form.get("fullname")       # use .get() safely
        specialization = request.form.get("specialization")
        pass_D = request.form.get("Password")

        new_doctor = Doctor(
            name=name,
            specialization=specialization,
            pass_D=pass_D,
            department_id=1
        )
        db.session.add(new_doctor)
        db.session.commit()
        return render_template("admin.html")

    # For GET requests, just render the HTML form
    return render_template("doctor.html")


# @app.route("/logout")
# def logout():
#     return "Logged out"

@app.route("/patient_history/<int:patient_id>/<int:appoint_id>/<int:doctor_id>",methods=['POST','GET'])
def view_patient(patient_id,appoint_id,doctor_id):
    patient =  Patient.query.filter_by(id=patient_id).first()
    doctor =  Doctor.query.filter_by(id=doctor_id).first()
    treatment = Treatment.query.filter_by(appointment_id=appoint_id).all()
    print(patient,doctor,treatment,'----------')
    return render_template("patient_history.html",patient=patient,doctor=doctor,history=treatment)

def doctor_appointments(doctor_id):
    patients_2=[]
    upcoming_appointment=[]
    appoint = Appointment.query.filter_by(doctor_id=doctor_id).all()
    for i in appoint:
                    
                    if i.patient_id==11112222233:
                        pass
                    else:
                        from datetime import datetime
                        print(datetime.now())
                        date=str(datetime.now()).split()[0]
                        time=str(datetime.now()).split()[1]
                        if int(time.split(':')[0] )in range(00,12):
                            st='am'
                        else:
                            st='pm'
                        patient_ = Patient.query.filter_by(id=i.patient_id).first()
                        # print(i)
                        if not patient_:
                            continue
                        if i.date.split('/')[0]==date.split('-')[-1] and i.time.split()[-1]==st:
                                upcoming_appointment=[{"id": patient_.id,"name":patient_.name, "age":patient_.age,"gender":patient_.gender,"contect":patient_.contact,"date":i.date,"time":i.time,'appoint':i.id}]
                            # 2025-11-18 16:51:04.245781
                        patients_2.append({"id": patient_.id,"name":patient_.name, "age":patient_.age,"gender":patient_.gender,"contect":patient_.contact,"date":i.date,"time":i.time,'appoint':i.id})
    # print(patients_2,"faizan check")
    return patients_2,upcoming_appointment


 

@app.route("/update_patient/<int:id>/<int:appoint_id>/<int:doctor_id>", methods=['POST','GET'])
def update_patient(id,appoint_id,doctor_id):
    # return f"Updating patient {id}"
    patient =  Patient.query.filter_by(id=id).first()
    if request.method=='POST':
        diagnosis=request.form.get('diagnosis')
        prescription=request.form.get('prescription')
        notes=request.form.get('notes')
        treat = Treatment(appointment_id=appoint_id,diagnosis=diagnosis,prescription=prescription,notes=notes)
        db.session.add(treat)
        db.session.commit()
        user = Doctor.query.filter_by(id=doctor_id).first()
        
                
        doctor = {
                    "id":user.id,
                    "name": user.name,
                    "specialization": user.specialization,
                    "department": "Cardiology",
                    "contact": user.contact

                }
        patients_2,upcoming_appointment=doctor_appointments(doctor_id)
        return render_template("doctor.html", doctor=doctor, appointments=upcoming_appointment,assigned_patients=patients_2)
 
    # return "nice"
    return render_template('patient_update.html', patient=patient,appoint_id=appoint_id,doctor_id=doctor_id)
@app.route('/cancel/<int:app_id>/<int:doct_id>')
def cancel_appointment(app_id, doct_id):
    appoint = Appointment.query.filter_by(id = app_id).first()
    if  appoint:
        db.session.delete(appoint)
        db.session.commit()
    else:
        user = Doctor.query.filter_by(id=doct_id).first()
        if user:
                    # print(user)
                    # return user
            doctor = {
                        "id":user.id,
                        "name": user.name,
                        "specialization": user.specialization,
                        "department": "Cardiology",
                        "contact": user.contact

                    }

                    
            patients_2,upcoming_appointment=doctor_appointments(user.id)
            return render_template("doctor.html", doctor=doctor, appointments=upcoming_appointment,assigned_patients=patients_2,message="Appoinment is not find")

        else:
                    return "<h3>❌ Invalid Doctor credentials or Doctor not found.</h3>"

    # return f"{doct_id}, {app_id}"

# Patient Page 
@app.route("/edit_profile_patient/<int:patient_id>",methods = ["GET","POST"])
def edit_profile_patient(patient_id):
    patient = Patient.query.filter_by(id = patient_id).first()
    if request.method == "POST":
        patient = Patient.query.filter_by(id = patient_id).first()

        patient.name = request.form['name']
        patient.age = request.form['age']
        patient.gender = request.form['gender']
        patient.contact = request.form['contact']
        db.session.add(patient)
        db.session.commit()
        patient = Patient.query.all()
        doctor = Doctor.query.all()
        appointment = Appointment.query.all()
        return render_template("admin.html",patients=patient,doctors=doctor,appointments=appointment)
    return render_template("edit_patient.html", patient = patient)
    # print(id)


@app.route('/history/<int:patient_id>', methods=['POST','GET'])
def history(patient_id):
    appointments = Appointment.query.filter_by(patient_id=patient_id).all()
    # if request.method=='POST':
    #     user = Patient.query.filter_by(id=patient_id).first()
    #     doctor = {
    #                     "id":user.id,
    #                     "name": user.name,
    #                     "specialization": user.specialization,
    #                     "department": "Cardiology",
    #                     "contact": user.contact

    #                 }

                    
    #     patients_2,upcoming_appointment=doctor_appointments(user.id)
    #     return render_template("doctor.html", doctor=doctor, appointments=upcoming_appointment,assigned_patients=patients_2)
                
    return render_template("appoint_history.html",assigned_patients=appointments)
from datetime import date, timedelta
def generate_availability(days=7):
    """Generate dynamic availability for next N days."""
    today = date.today()
    availability = {}

    for i in range(days):
        day = today + timedelta(days=i)
        formatted_date = day.strftime("%d/%m/%Y")

        # Example: Weekend vs Weekday slots
        if day.weekday() >= 5:  # Saturday or Sunday
            slots = [
                {"time": "10:00 - 2:00 pm", "type": "morning","status":False},
                {"time": "05:00 - 9:00 pm", "type": "evening","status":False}
            ]
        else:
            slots = [
                {"time": "08:00 - 12:00 am", "type": "morning","status":False},
                {"time": "04:00 - 9:00 pm", "type": "evening","status":False}
            ]
        availability[formatted_date] = slots

    return availability

def doc_check_appoint(doc_id):
    availability_data = generate_availability(days=7)
    doc_appoint=Appointment.query.filter_by(doctor_id=doc_id).all()
    for doc_k in availability_data.keys():
        for i in range(len(doc_appoint)):

            if doc_k== doc_appoint[i].date:
                print(doc_k, doc_appoint[i].date,"Check date")
                for slot in availability_data[doc_k]:
                    if slot['time']==doc_appoint[i].time and doc_appoint[i].status:
                      

                        slot['status']=True
    return availability_data

@app.route('/booking/<int:doc_id>/<int:pat_id>')
def booking(doc_id,pat_id):
    availability_data = doc_check_appoint(doc_id)
    return render_template("availability.html", availability=availability_data, selected_slot=None,pat_id=pat_id,doc_id=doc_id)



@app.route('/book/<int:doc_id>/<int:pat_id>', methods=['POST'])
def book(doc_id,pat_id):
    selected_slot = request.form.get('selected_slot')
    date_time=selected_slot.split('  ')[0].split()
    # print(time, "===============slot===")
    new_appointment = Appointment(patient_id=pat_id,doctor_id=doc_id ,date = date_time[0], time =' '.join(date_time[1:]), status = 1 )
    db.session.add(new_appointment)
    db.session.commit()
    # print(new_appointment,"====")

    availability_data = doc_check_appoint(doc_id)
    
    return render_template("availability.html", availability=availability_data, selected_slot=None,pat_id=pat_id,doc_id=doc_id)


    # return f"You booked slot: ,{pat_id},{doc_id},{date_time[0]},{' '.join(date_time[1:])}"


@app.route('/department/<int:dept_id>/<int:pat_id>', methods=["GET", "POST"])
def department(dept_id,pat_id):

    # speclization = request.form.get('specialization')
    # doc_d_id = request.form.get('d')
    dept_u = Department.query.filter_by( id = dept_id).first()

    docts = Doctor.query.filter_by(specialization = dept_u.name).all()
    if len(docts)==0:
        docts = Doctor.query.filter_by(specialization = dept_u.name.lower()).all()

    # print(dept_id,dept_u.name, docts,"===============")
    # department = Department.query.get_or_404(dept_id)
    # return render_template('department.html', department=department)
    # print(docts)
    return render_template("department.html" , dept = dept_u, docts=docts,pat_id=pat_id)

def depart():
        alldocs = Department.query.all()
                     
        departments_=[]
        check_L=[]
        for i in range(len(alldocs)):
            if alldocs[i].name not in check_L:
                departments_.append({"id": alldocs[i].id, "name":alldocs[i].name})
                check_L.append(alldocs[i].name)
        return departments_
def appoint(user):
        appoint=Appointment.query.filter_by(patient_id=user.id).all()
        appointments_2 = [ ]
                        
        for  p in range(len(appoint)):
            doc= Doctor.query.filter_by(id=appoint[p].doctor_id).first()
            appointments_2.append({"id":appoint[p].id, "Patient_name":user, "doctor_name":doc.name,"department": doc.specialization, "date":appoint[p].date, "time": appoint[p].time})
        return appointments_2

@app.route('/cancel/<int:appt_id>/<int:user_id>', methods=['POST','GET'])
def cancel(appt_id,user_id):
    appoint_ = Appointment.query.filter_by(id=appt_id).first()
    
    if appoint_:
        db.session.delete(appoint_)
        db.session.commit()
    # print(user,"cancle appoinment")
    else:
        user= Patient.query.filter_by(id=user_id).first()

    return render_template(
                        "patients.html",
                        patient_id=user_id,
                        departments=depart(),
                        appointments=appoint_(user)
                    )
    # return "Cancle"

@app.route('/doctor/<int:doctor_id>/availability', methods=['POST','GET'])
def provide_avalibility(doctor_id):
    availability_data = doc_check_appoint(doctor_id)
    
    return render_template("availability.html", availability=availability_data, selected_slot=None,pat_id=11112222233,doc_id=doctor_id)

@app.route('/view_doctor/<int:doctor_id>', methods=['POST','GET'])
def view_doctor(doctor_id):
    doctor = Doctor.query.filter_by(id = doctor_id).first()
    return render_template("view_details.html", doctor = doctor)

@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')

        # Check role and authenticate
        if role == "Admin":
            user = Admin.query.filter_by(username = username).first()
            
            if user:
                if user.check_password(password):
                    doctors = Doctor.query.all()
                    patients = Patient.query.all()
                    
                    appointments = Appointment.query.all()
                    return render_template("admin.html", doctors=doctors, patients=patients, appointments=appointments)
                                    # return render_template("admin.html", admin=user)
                
            else:
                return "<h3>❌ Invalid Admin credentials or Admin not found.</h3>"

        elif role == "Doctor":
            user = Doctor.query.filter_by(name=username, pass_D=password).first()
            if user:
                # print(user)
                # return user
                doctor = {
                    "id":user.id,
                    "name": user.name,
                    "specialization": user.specialization,
                    "department": "Cardiology",
                    "contact": user.contact

                }

                
                patients_2,upcoming_appointment=doctor_appointments(user.id)
                return render_template("doctor.html", doctor=doctor, appointments=upcoming_appointment,assigned_patients=patients_2)
             
            else:
                return "<h3>❌ Invalid Doctor credentials or Doctor not found.</h3>"

        elif role == "Patient":
            user = Patient.query.filter_by(name=username, pass_P=password).first()

            if user:
             
                    return render_template(
                        "patients.html",
                        patient_name = user.name,
                        patient_id=user.id,
                        departments=depart(),
                        appointments=appoint(user),
                    )
            else:
                return "<h3>❌ Invalid Patient credentials or Patient not found.</h3>"

        else:
            return "<h3>⚠️ Invalid role selected.</h3>"

    # Default GET request (show login page)
    return render_template("login.html")

@app.route("/register", methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        specialization = request.form['specialization']
        age = request.form['age']
        gender = request.form['gender']
        contact = request.form['contact']
        department_id = request.form['department']
        role = request.form['role']
        # print(username, password, role, age, gender, contact,department_id)
        if role == 'Admin':
            new_admin = Admin(username = username, pass_hash = password)
            db.session.add(new_admin)
            db.session.commit() 
            print("Admin ragister sucessfully ")
        elif role == "Patient":
            new_patient = Patient(name=username, age=age, gender=gender, contact=contact, pass_P= password)
            db.session.add(new_patient)
            db.session.commit()  
            print("Patient ragister sucessfully ")
        elif role == 'Docter':
            new_doctor = Doctor(name=username, specialization = specialization, department_id = int(department_id), contact = contact, pass_D = password)
            db.session.add(new_doctor)
            db.session.commit() 
            # print("Doctor ragister sucessfully ")
            return "Doctor ragister sucessfully "
        # return f"<h2>Registration successful for user: {username,password}</h2>"
        return render_template('login.html') 
         

    return render_template('Register.html')


if __name__ == '__main__':
    with app.app_context():
        # Create all tables
        db.create_all()

        # Check if admin exists; if not, create one
        admin = Admin.query.filter_by(username='umrairshad').first()
        if not admin:
            new_admin = Admin(username='umrairshad')
            new_admin.set_password('umra@123')
            db.session.add(new_admin)
            db.session.commit()
            print("✅ Default admin created: username='admin', password='admin'")
        else:
            print("✅ Admin already exists")

    app.run(debug=True,threaded=False)

