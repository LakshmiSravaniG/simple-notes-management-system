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

```
![Home](screenshot/home.png)

```

## Register Page

```
![Register](screenshot/register.png)

```


## Login Page

```
![Login](screenshot/login.png)
```

## Dashboard

```
![Dashboard](screenshot/dashboard.png)
```

## Notes Management

```
![Notes](screenshot/addnotes.png)

![Notes](screenshot/viewnotes.png)
```
## File Management
```
![Files](screenshot/uploadfile.png)

![File](screenshot/viewfiles.png)
```

---

# 6. Scope of Improvements

Future improvements planned:

## Security Enhancements

- Password hashing using bcrypt
- JWT authentication
- Role-based access control


## Performance Improvements

- Database indexing
- Pagination
- Advanced search filters


## Storage Improvements

- AWS S3 integration
- Cloud database deployment


## User Interface Improvements

- Rich text editor
- Dark/light theme
- User profile management
- Mobile application


## Deployment Improvements

- Docker support
- CI/CD pipeline
- Cloud deployment using AWS/Azure


---

# Conclusion

The **Simple Notes Management System** demonstrates complete full-stack development using Flask and MySQL.

The project covers authentication, database management, CRUD operations, email verification, file handling, and Excel export functionality, providing a complete solution for personal note and file management.

---

# 👩‍💻 Author

**Lakshmi Sravani G**

