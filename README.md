# Secure File Management Backend (Django + DRF)

## Objective
A secure file management backend built using **Django** and **Django REST Framework (DRF)**.  
The system allows authenticated users to:
- Create folders
- Upload files inside folders
- Access only their own folders and files  
All interactions are via **REST APIs** (no frontend).

---

## Features
- JWT Authentication using `djangorestframework-simplejwt`
- Folder management (create, list)
- File upload with type restrictions (PDF, JPG, JPEG, PNG)
- Secure file access (only owner can download)
- Postman collection for API testing

---

## Requirements
- Python 3.10+
- Django 4.x
- Django REST Framework
- djangorestframework-simplejwt
- Pillow

## Installation
- Download the Project Zip File
- Extract the Zip file
- Open the folder
- cd file_management
```bash
    python -m env env
    cd env\Scripts\activate
    cd ../..
    pip install -r requirements.txt
```

## Configuration
Create .env file:
```bash
    DJANGO_SECRET_KEY=your_secret_key
    DEBUG=True
    ALLOWED_HOSTS=[]
    DB_ENGINE=database_engine
    DB_NAME=db_name
    DB_USER=db_username
    DB_PASSWORD=db_password
    DB_HOST=host_name (localhost)
    DB_PORT=5432
```
Apply migrations:
```bash
    python manage.py migrate
```
## Running the Server
```bash
    python manage.py runserver
```
Default URL: http://localhost:8000/

## API Endpoints

### Authentication
- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/refresh/

### Folders
- POST /api/folders/
- GET /api/folders/

### Files
- POST /api/files/
- GET /api/files/
- GET /api/files/{id}/download/

## File Upload Rules
- Allowed types: PDF, JPG, JPEG, PNG
- Files linked to folder and owner
- Accessing others’ files returns 403 Forbidden





