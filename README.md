# 📝 Simple Notes Management System (SNM)

## 📌 Project Overview

**Simple Notes Management System (SNM)** is a full-stack web application developed using **Python Flask and MySQL** that helps users securely manage their personal notes and files.

The application provides user authentication, OTP-based email verification, CRUD operations for notes, file upload/download functionality, search functionality, and Excel data export.

The project follows a structured Flask architecture where the frontend communicates with Flask backend routes, which handle business logic and database operations.

---

# 1. Requirements

## Functional Requirements

### User Authentication
- User registration
- Email verification using OTP
- Login and logout
- Session-based authentication
- Forgot password and password reset

### Notes Management
- Add notes
- View all notes
- View individual notes
- Update notes
- Delete notes
- Search notes

### File Management
- Upload files
- View uploaded files
- Download files
- Delete files

### Data Management
- Export notes data into Excel format


## System Requirements

| Component | Requirement |
|---|---|
| Programming Language | Python |
| Framework | Flask |
| Database | MySQL |
| Frontend | HTML, CSS, Jinja2 |
| IDE | Visual Studio Code |
| Browser | Chrome / Edge |

---

# 2. Project Stack and Architecture

## Technology Stack

### Frontend
- HTML5
- CSS3
- Jinja2 Templates
- Responsive Web Design


### Backend
- Python
- Flask Framework


### Database
- MySQL


### Libraries Used

- Flask
- Flask Session
- MySQL Connector
- Flask Excel
- SMTP Email Service
- ItsDangerous


---

# 🏗️ System Architecture


```
                    User
                     |
                     |
                     v

              Web Browser

                     |
                     |
                     v

          HTML + CSS + Jinja Templates

                     |
                     |
                     v

              Flask Application

        --------------------------------

        |              |               |

        v              v               v

 Authentication   Notes Module    File Module

        |              |               |

        --------------------------------

                     |
                     v

              MySQL Database

                     |
                     v

              Email SMTP Service

        (OTP Verification & Password Reset)

```

### Architecture Explanation

- Users interact with the application through the browser.
- Flask handles requests and application logic.
- Jinja templates generate dynamic HTML pages.
- MySQL stores user details, notes, and file information.
- SMTP service sends OTP verification and password reset emails.


![SNM](screenshot/snm.png)
---

# 3. Application Modules

## 🔐 Authentication Module

Handles user account operations.

Features:
- Registration
- OTP verification
- Login validation
- Logout
- Password reset


---

## 📝 Notes Management Module

Provides complete note management functionality.

Features:
- Create notes
- Read notes
- Update notes
- Delete notes
- Search notes


---

## 📂 File Management Module

Handles user file operations.

Features:
- Upload files
- Store files in database
- View files
- Download files
- Delete files


---

## 📊 Excel Export Module

Allows users to export notes data.

Features:
- Fetch notes from database
- Convert data into Excel format
- Download Excel file


---

# 4. Functionalities and Explanation

## 1. User Registration with OTP Verification

- User enters username, email, and password.
- System checks whether email already exists.
- OTP is generated automatically.
- OTP is sent through email.
- After successful verification, user details are stored in MySQL.


---

## 2. Login Authentication

- User enters email and password.
- Flask validates credentials from database.
- A session is created after successful login.
- User gets access to dashboard features.


---

## 3. Notes CRUD Operations

Users can manage notes using CRUD operations:

### Create
Users can add new notes with title and description.

### Read
Users can view all notes and individual note details.

### Update
Users can modify existing notes.

### Delete
Users can remove notes permanently.


---

## 4. File Management

- Users can upload files.
- File data is stored in MySQL.
- Uploaded files can be viewed or downloaded.
- Users can delete unwanted files.


---

## 5. Search Functionality

Users can search notes based on:

- Note ID
- Title
- Description
- Created date


---

## 6. Password Recovery

- User enters registered email.
- Reset link is sent through email.
- User creates a new password.
- Password is updated in database.


---

# 5. Screenshots

## Home page


![Home](screenshot/home.png)

---


## Register Page


![Register](screenshot/register.png)

---


## Login Page


![Login](screenshot/login.png)

---

## Dashboard


![Dashboard](screenshot/dashboard.png)

---


## Notes Management


![Notes](screenshot/addnotes.png)


![Notes](screenshot/viewnotes.png)


---


## File Management

![Files](screenshot/uploadfile.png)

![File](screenshot/viewfiles.png)


---

## 6. Project Structure

```text
simple-notes-management-system
│
├── snmprj/
│
├── static/
│
├── templates/
│
├── screenshot/
│
├── app.py
├── cmail.py
├── otp.py
├── stoken.py
│
├── data.sql
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

### Important Files

| File | Purpose |
|---|---|
| app.py | Main Flask application and routes |
| cmail.py | Email-related functionality |
| otp.py | OTP-related functionality |
| stoken.py | Token-related functionality |
| data.sql | SQL database script |
| requirements.txt | Python dependencies |
| Procfile | Deployment process configuration |

## 7. Installation and Setup

### Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench (Optional)
- Git
- Visual Studio Code
- Web Browser

### Clone Repository

```bash
git clone https://github.com/LakshmiSravaniG/simple-notes-management-system.git
```

### Navigate to Project Directory

```bash
cd simple-notes-management-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

1. Start the MySQL server.
2. Create the required database.
3. Import the provided `data.sql` file.
4. Configure the database connection details according to the application configuration.

### Configure Email Settings

Configure the required SMTP email credentials for OTP verification and password reset functionality.

### Run Application

```bash
python app.py
```

Open the browser and access:

```text
http://127.0.0.1:5000/
```

The application runs in the local development environment.

## 8. Technologies and Concepts Used

The following technologies and programming concepts were used while developing the application:

- Python Programming
- Flask Framework
- Flask Routing
- HTTP Request Handling
- HTML and CSS
- Jinja2 Template Rendering
- MySQL Database Connectivity
- SQL Queries
- CRUD Operations
- Session Management
- OTP-Based Email Verification
- SMTP Email Integration
- File Handling
- Search Functionality
- Excel Data Export
- Token-Based Password Reset

## 9. Security

The application includes authentication and session-based access control.

### Implemented Security-Related Functionality

- OTP-based email verification
- Login validation
- Session-based authentication
- Password reset through email verification
- Token-based password reset functionality

### Future Security Enhancements

- Password hashing using bcrypt
- JWT authentication
- Role-based access control

## 10. Running the Application Locally

The Simple Notes Management System is currently designed to run in a local development environment.

After completing the installation and database configuration, start the Flask application:

```bash
python app.py
```

Access the application through:

```text
http://127.0.0.1:5000/
```

Users can access the application through their local browser.

## 11. Scope of Improvements

### Security Enhancements
- Implement password hashing using bcrypt.
- Introduce JWT authentication.
- Add role-based access control.

### Performance Improvements
- Implement database indexing.
- Add pagination.
- Improve search filters.

### Storage Improvements
- Integrate AWS S3 for file storage.
- Use cloud database services.

### User Interface Improvements
- Add a rich text editor.
- Introduce dark and light themes.
- Add user profile management.
- Develop a mobile application.

### Deployment Improvements
- Deploy the application using AWS or Azure.
- Introduce Docker integration.
- Implement CI/CD pipelines.

## 12. Conclusion

The Simple Notes Management System demonstrates full-stack web application development using Python Flask and MySQL.

The project provides practical experience in user authentication, database management, CRUD operations, email verification, file handling, and Excel data export.

It helped develop an understanding of how frontend, backend, and database technologies work together to build a functional web application.

## 👩‍💻 Author

**Lakshmi Sravani G**

GitHub: https://github.com/LakshmiSravaniG

## 📄 License

This project is created for learning and portfolio purposes.