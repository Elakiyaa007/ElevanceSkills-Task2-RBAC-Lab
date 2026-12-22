# Task 2 – Role-Based Access Control (RBAC) Lab

## Project Overview
This project is an educational Flask-based web application prototype designed to demonstrate Role-Based Access Control (RBAC).

## Technologies Used
- Python 3
- Flask
- HTML
- CSS

## Features
- Three demo roles: Admin, User, and Guest.
- Role-based dashboard.
- Admin-only demo page.
- Access-denied response for non-admin roles.
- Logout functionality.

## Project Structure
```text
06_Web_App_Prototype/
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── dashboard.html
└── static/
    └── style.css
```

## Local Setup
1. Install Python 3.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Run the application:

   `python app.py`

4. Open `http://127.0.0.1:5000` in your browser.

## Testing
The prototype was tested with the following demo roles:

| Role | Admin Page Result |
|---|---|
| Admin | Access granted |
| User | Access denied |
| Guest | Access denied |

## Important Note
This is a local educational prototype only. The role selector is for demonstration and does not provide real user authentication. It is not intended for production use.

## Internship
ElevanceSkills Cybersecurity Internship – Task 2

**Status:** Educational prototype created; full lab documentation and original training-project integration are pending.
