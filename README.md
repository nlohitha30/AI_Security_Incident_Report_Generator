# 🛡️ AI Security Incident Report Generator

A modern Flask-based web application that helps organizations **record, manage, and generate security incident reports** efficiently. The application allows users to register, log in securely, upload incident details, view incident history, and generate downloadable PDF reports.

---

# 🚀 Features

✅ User Registration & Login Authentication

✅ Secure Dashboard

✅ Upload Security Incidents

✅ View Incident History

✅ Generate Security Reports

✅ Download Reports as PDF

✅ SQLite Database Integration

✅ Responsive and Modern User Interface

✅ User-wise Incident Management

---

# 🛠️ Technologies Used

* 🐍 Python 3
* 🌐 Flask
* 🗄️ SQLite
* 🔐 Flask-Login
* 📄 ReportLab (PDF Generation)
* 🎨 HTML5
* 💙 CSS3
* ⚡ Jinja2 Templates
* 🧩 SQLAlchemy ORM

---

# 📂 Project Structure

```
AI_Security_Incident_Report_Generator/
│
├── app.py
├── config.py
├── database.py
├── models.py
├── report_generator.py
├── requirements.txt
├── README.md
│
├── ml/
│
├── static/
│   ├── css/
│   ├── images/
│   └── uploads/
│
├── templates/
│   ├── dashboard.html
│   ├── login.html
│   ├── register.html
│   ├── upload.html
│   ├── history.html
│   └── report.html
│
└── instance/
```

---

# 💻 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/nlohitha30/AI_Security_Incident_Report_Generator.git
```

### 2️⃣ Move into the Project Folder

```bash
cd AI_Security_Incident_Report_Generator
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Application

```bash
python app.py
```

---

# 🌟 Modules

### 👤 User Authentication

* Register
* Login
* Logout

---

### 📥 Upload Incident

Users can upload:

* Incident Title
* Incident Type
* Description
* Severity Level

---

### 📚 Incident History

Displays all previously uploaded incidents belonging to the logged-in user.

---

### 📄 Generate Report

Generate a professional Security Incident Report.

The report contains:

* Incident Title
* Incident Type
* Description
* Severity
* User Information

Users can download the report as a PDF.

---

# 📸 Screenshots

Add screenshots here:

* 🏠 Dashboard
* 🔐 Login Page
* 📝 Register Page
* 📥 Upload Incident
* 📚 Incident History
* 📄 Report Page
* 📑 Downloaded PDF

---

# 🔒 Security Features

* 🔐 Password Authentication
* 👤 User-specific Incident Storage
* 🚫 Unauthorized Access Protection
* 🔑 Session Management
* 📄 Secure PDF Report Generation

---

# 🎯 Future Enhancements

* 🤖 AI-Based Threat Analysis
* 📊 Interactive Dashboard Charts
* 📈 Incident Analytics
* 📧 Email Notifications
* ☁️ Cloud Database Integration
* 🔍 Search & Filter Incidents
* 📱 Mobile Responsive Design
* 🌐 Deployment on Render or Railway
* 🧠 AI Risk Prediction
* 📤 Export Reports in Multiple Formats

---

# 📦 Requirements

* Python 3.11+
* Flask
* Flask-Login
* Flask-SQLAlchemy
* ReportLab

Install all requirements using:

```bash
pip install -r requirements.txt
```

---

# 👩‍💻 Author

**Lohitha Nemallapudi**

📧 GitHub: https://github.com/nlohitha30

---

# ⭐ Support

If you found this project helpful,

⭐ Star this repository

🍴 Fork it

🐞 Report Issues

💡 Suggest Improvements

---

# 📜 License

This project is developed for educational and learning purposes.

---

# ❤️ Thank You

Thank you for visiting this project!

If you like this project, don't forget to ⭐ **Star the Repository** and share it with others.

Happy Coding! 🚀💙
