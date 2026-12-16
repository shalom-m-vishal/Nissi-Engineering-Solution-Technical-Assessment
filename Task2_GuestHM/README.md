# Guest House Management System

A web-based Guest House Management System developed using **Python and
Django**. The application helps administrators manage guest house
operations and allows employees to access relevant services through a
separate user interface.

## Project Overview

The system provides a centralized interface for managing employees,
beds, washing machines, cleaning schedules, and employee complaints. It
uses Django's authentication and database features to support
login-protected workflows and persistent records.

## Features

### Admin Module

-   Admin login and logout.
-   Admin dashboard with navigation to management sections.
-   Employee/user management.
-   Bed management, including bed records and assignment/release
    workflows.
-   Washing machine management.
-   Washing machine usage history.
-   Cleaning schedule management.
-   Issue and complaint management.
-   Search and filter complaints by title/employee, category, and
    status.
-   View complaint details and manage complaint status.

### Employee Module

-   Employee registration and login.
-   Employee dashboard.
-   Access to guest house information and available services.
-   View bed-related information.
-   Raise an issue or complaint with a category, title, description, and
    optional photograph.

## Technology Stack

  Component                 Technology
  ------------------------- -----------------------
  Backend                   Python, Django
  Frontend                  HTML, CSS
  Database                  SQLite
  Template Engine           Django Templates
  Authentication            Django Authentication
  Development Environment   Visual Studio Code

## Project Structure

``` text
Task2_GuestHM/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   └── ...
│
├── guesthouse/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── management/
│   ├── migrations/
│   ├── templates/
│   └── ...
│
├── userpanel/
│   ├── migrations/
│   ├── templates/
│   └── ...
│
├── templates/
│   └── management/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
├── db.sqlite3
├── manage.py
└── README.md
```

*The structure above is representative; your local project may contain
additional files and modules.*

## Prerequisites

-   Python 3.10 or later
-   pip
-   Visual Studio Code or another Python IDE

## Installation and Setup

### 1. Clone or download the project

``` bash
git clone https://github.com/shalom-m-vishal/Nissi-Engineering-Solution-Technical-Assessment.git
cd Nissi-Engineering-Solution-Technical-Assessment/Task2_GuestHM
```

If you received the project as a ZIP file, extract it and open the
project folder in your terminal.

### 2. Create a virtual environment

``` bash
python -m venv venv
```

Activate it on Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Django

If a `requirements.txt` file is available:

``` bash
pip install -r requirements.txt
```

Otherwise, install Django:

``` bash
pip install django
```

### 4. Apply database migrations

``` bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create an administrator account

``` bash
python manage.py createsuperuser
```

Follow the prompts to create the account. Use the application's
configured admin login flow when running the project.

### 6. Start the development server

``` bash
python manage.py runserver
```

Open the application in your browser:

``` text
http://127.0.0.1:8000/
```

## Configuration Notes

-   The project uses SQLite by default.
-   Static assets are stored in the `static/` directory.
-   Uploaded media files are stored in the `media/` directory.
-   The Django settings configure the application timezone as
    `Asia/Kolkata`.
-   For deployment, configure a secure `SECRET_KEY`, set
    `DEBUG = False`, configure `ALLOWED_HOSTS`, and use a
    production-ready database and web server.

## Validation

Run Django's system check:

``` bash
python manage.py check
```

Run the automated test suite:

``` bash
python manage.py test
```

## Usage

1.  Start the Django development server.
2.  Open the application in a browser.
3.  Sign in using an administrator or employee account.
4.  Administrators can manage employees, beds, washing machines,
    cleaning schedules, and complaints.
5.  Employees can access their dashboard and submit complaints where
    required.

## Future Enhancements

-   Role-based permission refinements.
-   Dashboard analytics and operational reports.
-   Email or in-app notifications for complaint updates.
-   Pagination and export options for management records.
-   Production deployment and automated backups.

## Author

**Mutti Reddy Shalom Vishal**

## License

This project was developed for technical assessment and learning
purposes. Add a license file if you intend to distribute it publicly.
