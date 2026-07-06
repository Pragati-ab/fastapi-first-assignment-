from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return {
        "message" : "Welcome to my first FastAPI assignment"
    }

@app.get('/about')
def about():
    return {
        "student_name" : "Pragati",
        "course" : "FastAPI",
        "topic" : "First API Assignment",
        "status" : "Learning"
    }

@app.get('/trainer')
def trainer():
    return {
        "name": "Hemanth",
        "role": "Trainer",
        "subject": "FastAPI"
    }

@app.get('/courses')
def courses():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 week"
        }
    ]

@app.get('/students')
def students():
    return [
        {
            "id": 1,
            "name": "Akhil",
            "course": "Python",
            "city": "Hyderabad"
        },
        {
            "id": 2,
            "name": "Sai",
            "course": "FastAPI",
            "city": "Vijayawada"
        }
    ]

@app.get('/college')
def college():
    return {
        "college_name": "MIET",
        "location": "Jammu",
        "department": "Computer Science",
        "current_module": "FastAPI Basics"
    }


@app.get('/technologies')
def technologies():
    return [
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]

@app.get('/students/{student_id}')
def get_student_by_id(student_id : int):
    return {
        "student_id" : student_id,
        "message" : "Learning Dynamic URL's"
    }


@app.get('/courses/{courses_id}')
def get_courses_by_id(courses_id : str):
    return {
        "course_id" : courses_id,
        "message" : "courses"
    }

@app.get('/books/{books_id}/author/{author_id}')
def get_book_author_by_id(books_id : str , author_id : str):
    return {
        "books_id" : books_id,
        "author_id" : author_id
    }

@app.get('/students/{student_id}/courses/{course_name}')
def get_student_id_course_name(student_id : int , course_name : str):
    return {
        "students_id" : student_id,
        "course_name" : course_name
    }
