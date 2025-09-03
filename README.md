_Student Project (Django API)_

This is a Django-based Student Management API that supports searching, sorting, and pagination.  
It demonstrates how to build a simple REST-style API using **Django ORM, Q objects, and Paginator** without using Django REST Framework.

## Features
- List students with JSON response  
- Search by name or course  
- Sort results (by name, age, or course)  
- Pagination (5 students per page)  
- Admin panel to manage students  

## Tech Stack
- Backend: Django 
- Database: SQLite 
- API Format: JSON

## Project Structure
student_project/
│── student_project/                     # Main project settings
│── studentapp/                          # Student app
│ │── models.py                          # Student model
│ │── views.py                           # API logic
│ │── urls.py                            # API routes
│ │── fixtures/                          # Sample data
│ │ └── students.json                    # 20 sample students
│── manage.py


## Setup
1) Clone repository
        git clone https://github.com/yourusername/student_project.git
        cd student_project
2) Create a virtual environment
        python -m venv <environment_name>
        <environment_name>\Scripts\activate
3) Install dependencies
4) Load sample data
        cd student_project
        python manage.py loaddata students
5) Start server
        python manage.py runserver

## API Endpoints
- Get students                                                GET /students/
- Pagination                                                  GET /students/?page=2
- Search (by name or course)                                  GET /students/?q=python
- Sort results                                                GET /students/?sort=age
                                                              GET /students/?sort=course
-Combined (search + sort + pagination)                        GET /students/?q=java&sort=age&page=1



HAPPY CODING!!!!

Copy code

