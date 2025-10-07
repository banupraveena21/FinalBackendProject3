
from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import db, Student
from config import *
from utils import send_email, send_sms

app = Flask(__name__)
app.config.from_object('config')
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        student = Student(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone'],
            course=request.form['course']
        )
        db.session.add(student)
        db.session.commit()
        flash('Registration successful!', 'success')
        return render_template('success.html', student=student)
    return render_template('register.html')

# Admin credentials (static for now)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if (request.form['username'] == ADMIN_USERNAME and 
            request.form['password'] == ADMIN_PASSWORD):
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    students = Student.query.all()
    return render_template('admin_dashboard.html', students=students)

@app.route('/admin/approve/<int:student_id>')
def approve(student_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))

    student = Student.query.get(student_id)
    if student:
        student.status = 'Approved'
        db.session.commit()
        send_email(student.email, "Admission Approved", f"Hello {student.name}, your admission has been approved.")
        send_sms(student.phone, "Your admission is approved.")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/reject/<int:student_id>')
def reject(student_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))

    student = Student.query.get(student_id)
    if student:
        student.status = 'Rejected'
        db.session.commit()
        send_email(student.email, "Admission Rejected", f"Hello {student.name}, your admission has been rejected.")
        send_sms(student.phone, "Your admission is rejected.")
    return redirect(url_for('admin_dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('admin_login'))

if __name__ == "__main__":
    app.run(debug=True)
