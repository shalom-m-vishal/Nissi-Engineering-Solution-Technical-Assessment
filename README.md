
# Project Assignments – Task 1 & Task 2

## Overview

This repository contains two application development projects demonstrating web development, authentication, database management, and administrative operations.

1. **Task 1 – Employee Attendance & RFID Door Access Management System**
2. **Task 2 – Guest House Management System**

---

# Task 1: Employee Attendance & RFID Door Access Management System

## 1. Project Description

An admin-only application designed to manage employee information, attendance-related records, RFID identification, and door access permissions.

The application allows administrators to manage employees, control access permissions, and review access history through an administrative dashboard.

## 2. Key Features

- **Admin Authentication:** Administrator login.
- **Admin Dashboard:** Centralized administrative interface.
- **Employee Management:**
  - View employee details.
  - Add new employees.
  - Edit employee information.
  - Delete employee records.
- **RFID Management:** Maintain employee RFID information.
- **Door Access Management:**
  - Enable or disable door access.
  - Manage employee access permissions.
- **Device Management:** Maintain device IDs and device names.
- **Access History:** Review employee access records.

## 3. Employee Information

The application manages information such as:

- Employee ID
- Employee Name
- Department
- RFID
- Device ID
- Device Name
- Door Access Permission

## 4. Scope

This project focuses on the administrative frontend application.

Physical RFID readers, hardware integration, and actual door-locking operations are outside the project scope.

## 5. Testing

An evaluator can:

1. Log in using an administrator account.
2. Access the admin dashboard.
3. View employee records.
4. Add, edit, and delete employees.
5. Enable or disable door access.
6. Review access history.

---

# Task 2: Guest House Management System

## 1. Project Description

A Django-based web application designed to simplify employee guest house administration.

The system provides employee registration and login, guest house information, bed allocation, washing machine management, kitchen cleaning schedules, and issue and complaint management.

Administrators can manage guest house operations through a centralized dashboard.

## 2. Key Features

### Employee Management

- Employee registration and authentication.
- Employee dashboard.
- Employee profile management.
- Admin-controlled employee management.

### Guest House Management

- Display guest house information.
- View guest house location.
- Access location through Google Maps.

### Bed Management

- Add and manage beds.
- View available and occupied beds.
- Assign beds to employees.
- Release assigned beds.

### Washing Machine Management

- Add and manage washing machines.
- Check machine availability.
- Start and stop machine usage.
- Maintain washing machine usage history.
- Manage machine maintenance information.

### Kitchen Cleaning Management

- Create cleaning schedules.
- Assign cleaning responsibilities.
- Track cleaning status.
- Upload cleaning completion photographs.

### Issue & Complaint Management

- Employees can submit issues and complaints.
- Support for different complaint categories.
- Upload photographs as supporting evidence.
- Track complaint status.
- Administrators can review and update complaints.
- Maintain complaint status history.
- HR response and email integration.

### Admin Dashboard

- Centralized management interface.
- Employee management.
- Bed management.
- Washing machine management.
- Cleaning schedule management.
- Issue and complaint management.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling |
| SQLite | Database |
| Pillow | Image processing |
| JavaScript | Frontend interactions |
| Google Maps | Guest house location |

## 4. Project Structure

The application is organized into separate Django applications and supporting directories.

- `accounts` – Authentication and registration.
- `userpanel` – Employee dashboard and user functionality.
- `management` – Administrative operations.
- `templates` – HTML templates.
- `static` – CSS and static assets.
- `media` – Uploaded photographs and files.

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/shalom-m-vishal/Nissi-Engineering-Solution-Technical-Assessment.git
```

### Step 2: Navigate to the Task 2 Project Folder

```bash
cd Nissi-Engineering-Solution-Technical-Assessment/Technical_Assessment_Nissi

```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install django pillow
```

If the project contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create administrator credentials.

### Step 8: Run the Development Server

```bash
python manage.py runserver
```

### Step 9: Open the Application

Visit:

```text
http://127.0.0.1:8000/
```

## 6. Application Access

| User Type | Access |
|---|---|
| Administrator | Admin dashboard and management modules |
| Employee | Employee registration, login, and dashboard |

Public employee registration is available. Administrator registration is restricted to existing administrators.

---

# General Project Information

## Project Objectives

- Develop practical web application solutions.
- Implement authentication and authorization.
- Perform database-driven CRUD operations.
- Build user-friendly interfaces.
- Organize application functionality into separate modules.
- Demonstrate practical backend and frontend development skills.

## Developer

**Mutti Reddy Shalom Vishal**

B.Tech – Computer Science and Engineering  
(Artificial Intelligence and Machine Learning)

Sri Venkateswara College of Engineering, Tirupati

---

## Notes

- Task 1 focuses on employee administration and RFID-based door access permission management.
- Task 2 focuses on guest house administration and employee services.
- Both projects are developed as separate applications.
- Use the respective project directory when installing dependencies and running an application.

---

**Developed by Mutti Reddy Shalom Vishal**
