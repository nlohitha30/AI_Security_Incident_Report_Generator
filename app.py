from flask import Flask, render_template, request, redirect, url_for, flash

from config import Config
from database import db
from models import User, Incident
from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)


# ---------------------------------
# Create Flask App
# ---------------------------------

app = Flask(__name__)

app.config.from_object(Config)



# ---------------------------------
# Database Setup
# ---------------------------------

db.init_app(app)



# ---------------------------------
# Login Setup
# ---------------------------------

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"



@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))





# ---------------------------------
# Home Page
# ---------------------------------

@app.route("/")
def home():

    return render_template("index.html")





# ---------------------------------
# Register
# ---------------------------------

@app.route("/register", methods=["GET","POST"])
def register():


    if request.method == "POST":


        fullname = request.form.get("fullname")

        email = request.form.get("email")

        password = request.form.get("password")



        existing_user = User.query.filter_by(
            email=email
        ).first()



        if existing_user:


            flash(
                "Email already exists!"
            )


            return redirect(
                url_for("register")
            )




        user = User(

            fullname=fullname,

            email=email,

            password=password

        )



        db.session.add(user)

        db.session.commit()



        flash(
            "Registration Successful! Please Login."
        )



        return redirect(
            url_for("login")
        )



    return render_template(
        "register.html"
    )






# ---------------------------------
# Login
# ---------------------------------

@app.route("/login", methods=["GET","POST"])
def login():


    if request.method == "POST":



        email = request.form.get("email")

        password = request.form.get("password")




        user = User.query.filter_by(

            email=email,

            password=password

        ).first()




        if user:



            login_user(user)



            flash(
                "Login Successful!"
            )



            return redirect(
                url_for("dashboard")
            )



        else:



            flash(
                "Invalid Email or Password"
            )



    return render_template(
        "login.html"
    )







# ---------------------------------
# Dashboard
# ---------------------------------

@app.route("/dashboard")
@login_required
def dashboard():


    return render_template(
        "dashboard.html"
    )







# ---------------------------------
# Upload Incident
# ---------------------------------

@app.route("/upload", methods=["GET","POST"])
@login_required
def upload():



    if request.method == "POST":



        title = request.form.get("title")
        incident_type = request.form.get("incident_type")
        description = request.form.get("description")
        severity = request.form.get("severity")





        incident = Incident(
            title=title,
            incident_type=incident_type,
            description=description,
            severity=severity,
        )

    





        db.session.add(
            incident
        )


        db.session.commit()





        flash(
            "Incident Uploaded Successfully!"
        )



        return redirect(
            url_for("history")
        )




    return render_template(
        "upload.html"
    )








# ---------------------------------
# Incident History
# ---------------------------------

@app.route("/history")
@login_required
def history():



    incidents = Incident.query.all()




    return render_template(

        "history.html",

        incidents=incidents

    )









# ---------------------------------
# Generate Report
# ---------------------------------

@app.route("/report")
@login_required
def report():



    incidents = Incident.query.all()




    return render_template(

        "report.html",

        incidents=incidents

    )








# ---------------------------------
# Logout
# ---------------------------------

@app.route("/logout")
@login_required
def logout():



    logout_user()



    flash(
        "Logged Out Successfully"
    )



    return redirect(
        url_for("login")
    )







# ---------------------------------
# Create Database
# ---------------------------------

with app.app_context():

    db.create_all()

@app.route("/download_report")
@login_required
def download_report():

    pdf_file = "Security_Incident_Report.pdf"

    incidents = Incident.query.all()

    data = [
        ["Title", "Incident Type", "Description", "Severity"]
    ]

    for incident in incidents:
        data.append([
            incident.title or "",
            incident.incident_type or "",
            incident.description or "",
            incident.severity or ""
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.darkblue),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
    ]))

    doc = SimpleDocTemplate(pdf_file)
    doc.build([table])

    return send_file(
        pdf_file,
        as_attachment=True
    )
# ---------------------------------
# Run Application
# ---------------------------------

if __name__ == "__main__":


    app.run(

        debug=True,

        host="127.0.0.1",

        port=5000

    )