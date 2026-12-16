# Employee Management System

## Project Overview

The Employee Management System is a web-based application developed
using Python Django, HTML, CSS, and SQLite. It is designed to manage
employee information and control employee access through a centralized
dashboard.

The application allows administrators to manage employee records,
monitor employee status, and control access permissions efficiently.

## Technologies Used

-   **Backend:** Python, Django
-   **Frontend:** HTML5, CSS3
-   **Database:** SQLite
-   **Development Tool:** Visual Studio Code

## Features

-   Admin Login and Authentication
-   Employee Dashboard
-   Add New Employees
-   View Employee Details
-   Update Employee Information
-   Delete Employee Records
-   Manage Employee Status (Active/Inactive)
-   Control Employee Access Permissions
-   Search and manage employee records
-   Navigation between application pages

## Employee Information

The system maintains the following employee details:

-   Employee ID
-   Employee Name
-   Email Address
-   Department
-   Designation
-   Employee Status
-   Access Permission
-   Created Date

## Project Structure

``` text
Task1_EmployeeSystem/
│
├── access_system/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── employees/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── db.sqlite3
├── manage.py
└── README.md
```



## Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/shalom-m-vishal/Nissi-Engineering-Solution-Technical-Assessment.git
```

### 2. Navigate to the Project Directory

``` bash
cd Nissi-Engineering-Solution-Technical-Assessment/Task1_EmployeeSystem
```

### 3. Create a Virtual Environment

``` bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

``` bash
venv\Scripts\activate
```

### 5. Install Django

``` bash
pip install django
```

### 6. Apply Database Migrations

``` bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser

``` bash
python manage.py createsuperuser
```

### 8. Run the Development Server

``` bash
python manage.py runserver
```

Open the following URL in your browser:

``` text
http://127.0.0.1:8000/
```

## Testing

The application was tested for the following functionalities:

-   User authentication
-   Employee creation
-   Employee record viewing
-   Employee information updates
-   Employee deletion
-   Employee active/inactive status
-   Access permission management
-   Page navigation
-   Button functionality

**Testing Status:** Completed.

## Future Enhancements

-   Role-Based Access Control
-   Employee Attendance Management
-   Salary Management
-   Export Employee Reports
-   Advanced Search and Filtering

## Author

**Mutti Reddy Shalom Vishal**

B.Tech -- Computer Science and Engineering (AI & ML)

GitHub: https://github.com/shalom-m-vishal

LinkedIn: https://linkedin.com/in/m-shalom-vishal-a6babb243

------------------------------------------------------------------------

Developed as part of a technical assessment.
