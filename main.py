from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref:
                filtered_students.append(student)
        return filtered_students
    return data

@app.get('/students/{id}')
async def get_student(id):
    for student in data:
        if student['id'] == id:
            return student

@app.get('/stats')
async def get_stats():
    degree_programme = {
        'Computer Science (Major)': 0,
        'Computer Science (Special)': 0,
        'Information Technology (Major)': 0,
        'Information Technology (Special)': 0
    }
    food_prefs = {
        'Chicken': 0,
        'Fish': 0,
        'Vegetable': 0
    }
    for student in data:
        if student['programme'] in degree_programme:
            degree_programme[student['programme']] += 1
        if student['pref'] in food_prefs:
            food_prefs[student['pref']] += 1
    
    return {
        'degree_programme': degree_programme,
        'food_prefs': food_prefs
    }

@app.get('/add/{a}/{b}')
async def add(a, b):
    return {'result': int(a) + int(b)}

@app.get('/subtract/{a}/{b}')
async def subtract(a, b):
    return {'result': int(a) - int(b)}

@app.get('/multiply/{a}/{b}')
async def multiply(a, b):
    return {'result': int(a) * int(b)}

@app.get('/divide/{a}/{b}')
async def divide(a, b):
    return {'result': round(int(a) / int(b), 2)}