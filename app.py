from flask import Flask, render_template,request,redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime 
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///Student.db"
app.config["UPLOAD_FOLDER"]="static/upload"
#os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
db = SQLAlchemy(app)
class student(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    name = db.Column(db.String(30),nullable = False)
    email = db.Column(db.String(30),nullable = True,unique=True)
    dob = db.Column(db.Date,nullable  = False)
    gender = db.Column(db.String(5),nullable = False)
    roll_no = db.Column(db.String(10),nullable = False)
    admission_date = db.Column(db.Date,nullable = False)
    course = db.Column(db.String(30),nullable = False)
    photo = db.Column(db.String(30),nullable = False)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    students=student.query.all()
    return render_template("index.html",students=students)
@app.route("/add_student",methods=['POST','GET'])
def Add_student():
    if request.method=='POST':
        name = request.form.get('name')
        email = request.form.get('email')
        dob = request.form.get('dob')
        dob= datetime.strptime(dob, "%Y-%m-%d").date()
        gender = request.form.get('gender')
        rollnumber = request.form.get('rollnumber')
        admissiondate = request.form.get('admissiondate')
        admissiondate= datetime.strptime(admissiondate, "%Y-%m-%d").date()
        course = request.form.get('course')
        photo = request.files['photo']
        photo_path=os.path.join(app.config['UPLOAD_FOLDER'],photo.filename)
        photo.save(photo_path)

        print({'name':name,'email':email,'dob':dob,'gender':gender,'rollnumber':rollnumber,'admissiondate':admissiondate,'course':course,'photo':photo})
        new_student=student(name=name,email=email,dob=dob,gender=gender,  roll_no=rollnumber,admission_date=admissiondate,course=course,photo=photo.filename)
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for('home')) 
    return render_template("add_student.html")

@app.route("/student_detailes/<int:student_id>",methods=['GET'])
def student_detailes(student_id):
    Student= student.query.get(student_id)
    return render_template("student_detailes.html",Student=Student)

@app.route("/update_student/<int:student_id>",methods=['GET', 'POST'])
def update_student(student_id):
    Student= student.query.get(student_id)
    if request.method=='POST':
            Student.name = request.form.get('name')
            Student.email = request.form.get('email')
            dob = request.form.get('dob')
            Student.dob= datetime.strptime(dob, "%Y-%m-%d").date()
            Student.gender = request.form.get('gender')
            Student.rollnumber = request.form.get('rollnumber')
            admission_date = request.form.get('admissiondate')
            Student.admissiondate= datetime.strptime(admission_date, "%Y-%m-%d").date()
            Student.course = request.form.get('course')
            photo = request.files['photo']
            photo_path=os.path.join(app.config['UPLOAD_FOLDER'],photo.filename)
            photo.save(photo_path)
            Student.photo = photo.filename
            db.session.commit()
            return render_template("index.html",students=students)
           
        
    return render_template("update_student.html",Student=Student)

@app.route("/delete_student/<int:student_id>", methods=["GET", "POST"])
def delete_student(student_id):
    Student = student.query.get(student_id)
    db.session.delete(Student)
    db.session.commit()
    return redirect(url_for('home')) 
print("hello world")

 
if __name__ == "__main__":
    app.run(debug=True)