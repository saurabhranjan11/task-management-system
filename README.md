# Task Management System 

A **role-based Task Management System** built using **FastAPI**, **MySQL**, and **JWT Authentication**.  
The system supports **user authentication, task assignment, and admin-level controls** with secure APIs.

This project is designed as an **M.Tech-level backend system** following **industry best practices**.

---

## 🔧 Tech Stack

- **Backend Framework**: FastAPI
- **Database**: MySQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (OAuth2 Password Flow)
- **Authorization**: Role-Based Access Control (RBAC)
- **API Docs**: Swagger UI
- **Language**: Python 3.x

---

## ✨ Features

### 👤 User Features
- User registration & login
- Secure JWT-based authentication
- View own profile (`/users/me`)
- Create tasks
- View tasks assigned to or created by the user
- Update & delete own tasks
- Filter & paginate tasks

### 🛠️ Admin Features
- View all users
- View all tasks
- Promote users to **ADMIN**
- Delete any task
- Update task status
- Protected admin-only APIs

### 🔐 Security Features
- Password hashing using **Argon2**
- JWT token-based authentication
- Role validation on protected endpoints
- Separation of user & admin responsibilities

---

## 📂 Project Structure

