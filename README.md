# Trekking Management App

## 📌 Overview

The **Trekking Management App** is a web-based application developed to manage trekking activities. It allows users to register and log in, view available treks, and book treks. An admin can add and manage trekking details and view all bookings.

The application is built using **Flask, Python, HTML, CSS, Bootstrap, and SQLite**.

## 🎯 Problem

Managing trekking activities manually can be difficult. Information about treks, users, and bookings may become difficult to organize and maintain.

This project solves the problem by providing a single web application where trekking information and bookings can be managed digitally.

## 💡 Solution

The Trekking Management App provides separate functionalities for users and the admin.

Users can:

* Register and log in.
* View available treks.
* See trek details.
* Book a trek.
* View their bookings.

The admin can:

* Access the admin dashboard.
* Add new treks.
* View available treks.
* View all user bookings.
* Manage trekking-related information.

The application stores the data in an **SQLite database**, which is created programmatically.

## 🛠️ Technologies Used

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Login
* SQLite
* HTML
* CSS
* Bootstrap
* Jinja2 Templates

## ✨ Features

* User registration and login
* Admin login and dashboard
* Trek listing
* Trek details
* Add new trek
* Trek booking
* My Bookings page for users
* View All Bookings for admin
* SQLite database
* User roles such as Admin and User
* Responsive interface using Bootstrap
* Logout functionality

## 📸 Screenshots

Add screenshots here.

Suggested screenshots:

* Home Page
* Register Page
* Login Page
* Available Treks Page
* Book Trek Page
* My Bookings Page
* Admin Dashboard
* Add Trek Page
* View All Bookings Page

## ⚙️ Installation

1. Install **Python** on your computer.

2. Open the project folder in VS Code or PowerShell.

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install the required packages:

```bash
pip install flask flask-sqlalchemy flask-login
```

6. Make sure the project files are arranged properly, including:

```text
trekkingManagement/
│
├── app.py
├── models.py
├── venv/
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── treks.html
│   ├── mybooking.html
│   ├── admin.html
│   ├── add_trek.html
│   └── view_bookings.html
│
└── instance/
    └── database.db
```

7. Run the application:

```bash
python app.py
```

8. Open the application in a browser using the local Flask URL shown in the terminal, usually:

```text
http://127.0.0.1:5000/
```

The SQLite database is created programmatically by the application.

## 🚀 Future Improvements

* Add trek images and a photo gallery.
* Add trek search and filtering.
* Add booking cancellation.
* Add booking confirmation.
* Add payment functionality.
* Add trek staff functionality.
* Add booking status management.
* Improve the UI design.
* Add more detailed admin management features.

## 👨‍💻 Author

**Laxmi**
