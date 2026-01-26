# 📌 ExpertSkills - E-Learning Platform

**ExpertSkills** is a comprehensive, functional e-learning platform designed to bridge the gap between learners and knowledge. It allows users to browse through a catalog of professional courses, view detailed descriptions, and enroll in their desired programs to advance their careers. The platform is built with a focus on ease of use, providing a seamless experience from registration to course management via a personalized dashboard.

---

## ✨ Features

* **User Authentication:** Complete Sign-up, Login, and Logout functionality for students.
* **Course Catalog:** A dynamic homepage featuring "Popular Courses" and a dedicated page for all available courses.
* **Search Functionality:** Users can search for specific courses by title or description using a keyword search.
* **Course Details & Enrollment:** Detailed views for each course with a one-click enrollment system for registered users.
* **Student Dashboard:** A personalized space where users can view and manage the courses they are currently enrolled in.
* **Course Management:** An admin-controlled backend for adding, updating, and managing courses and student data.
* **Contact System:** An integrated contact form for user inquiries, support, or feedback.
* **Responsive Design:** A clean, modern UI featuring team profiles, scholarship information, and global certification highlights.

---

## 🛠️ Tech Stack

* **Backend:** Python, Django Framework.
* **Frontend:** HTML5, CSS3, Django Template Language.
* **Database:** SQLite (Default) / PostgreSQL.
* **Icons & UI:** FontAwesome.
* **Authentication:** Django Auth System (login, logout, @login_required).

---

## 📁 Folder Structure

```text
expertskills-root/
├── core/                  # Project settings and configurations
├── courses/               # Main application logic
│   ├── migrations/        # Database migration files
│   ├── static/            # CSS, Images (e.g., person1.png), and JS files
│   ├── templates/         # HTML templates (home.html, course_detail.html, etc.)
│   ├── forms.py           # Custom user and contact forms
│   ├── models.py          # Database schemas (Course, User, Contact)
│   ├── urls.py            # App-specific routing
│   └── views.py           # Logic for home, enrollment, and dashboard
├── screenshots/           # UI screenshots for documentation
├── manage.py              # Django command-line utility
└── requirements.txt       # Project dependencies

```

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/FAHAD-ALI-github/expertskills

# Navigate into the project directory
cd expertskills

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Create a superuser to access the Admin Panel (where you add courses)
python manage.py createsuperuser

# Run the project
python manage.py runserver

```

---

## 🌐 Live Demo

[🔗 Live Site](https://expertskills.pythonanywhere.com/)

---

## 👤 Author

**Fahad Ali** GitHub: [@FAHAD-ALI-github](https://github.com/FAHAD-ALI-github)

LinkedIn: [fahadali1078](https://www.linkedin.com/in/fahadali1078/)

