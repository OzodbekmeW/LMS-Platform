import json
import os

class Database:
    def __init__(self, data_folder="data"):
        self.data_folder = data_folder
        self._ensure_folder_exists()
        self._ensure_default_files()
    
    def _ensure_folder_exists(self):
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
    
    def _ensure_default_files(self):
        default_files = {
            "students.json": {"students": []},
            "teachers.json": {"teachers": []},
            "admins.json": {
                "admins": [
                    {
                        "id": 1,
                        "username": "admin",
                        "password": "admin123",
                        "full_name": "Administrator",
                        "role": "admin",
                        "created_at": "2025-01-01 00:00:00"
                    }
                ]
            },
            "courses.json": {
                "courses": [
                    {"id": 1, "name": "Python dasturlash", "teacher_id": None},
                    {"id": 2, "name": "Web dasturlash", "teacher_id": None},
                    {"id": 3, "name": "Ma'lumotlar bazasi", "teacher_id": None}
                ]
            },
            "tasks.json": {"tasks": []},
            "tests.json": {"tests": []},
            "grades.json": {"grades": []},
            "messages.json": {"messages": []}
        }
        
        for filename, default_data in default_files.items():
            filepath = os.path.join(self.data_folder, filename)
            if not os.path.exists(filepath):
                self._save_file(filename, default_data)
    
    def _load_file(self, filename):
        filepath = os.path.join(self.data_folder, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_file(self, filename, data):
        filepath = os.path.join(self.data_folder, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    
    # ==================== STUDENTS ====================
    def get_students(self):
        data = self._load_file("students.json")
        return data.get("students", [])
    
    def add_student(self, student):
        data = self._load_file("students.json")
        data["students"].append(student)
        self._save_file("students.json", data)
    
    def update_student(self, student_id, updated_data):
        data = self._load_file("students.json")
        for i, student in enumerate(data["students"]):
            if student["id"] == student_id:
                data["students"][i].update(updated_data)
                self._save_file("students.json", data)
                return True
        return False
    
    def delete_student(self, student_id):
        data = self._load_file("students.json")
        data["students"] = [s for s in data["students"] if s["id"] != student_id]
        self._save_file("students.json", data)
    
    def find_student_by_username(self, username):
        for student in self.get_students():
            if student["username"] == username:
                return student
        return None
    
    def get_next_student_id(self):
        students = self.get_students()
        if not students:
            return 1
        return max(s["id"] for s in students) + 1
    
    # ==================== TEACHERS ====================
    def get_teachers(self):
        data = self._load_file("teachers.json")
        return data.get("teachers", [])
    
    def add_teacher(self, teacher):
        data = self._load_file("teachers.json")
        data["teachers"].append(teacher)
        self._save_file("teachers.json", data)
    
    def update_teacher(self, teacher_id, updated_data):
        data = self._load_file("teachers.json")
        for i, teacher in enumerate(data["teachers"]):
            if teacher["id"] == teacher_id:
                data["teachers"][i].update(updated_data)
                self._save_file("teachers.json", data)
                return True
        return False
    
    def delete_teacher(self, teacher_id):
        data = self._load_file("teachers.json")
        data["teachers"] = [t for t in data["teachers"] if t["id"] != teacher_id]
        self._save_file("teachers.json", data)
    
    def find_teacher_by_username(self, username):
        for teacher in self.get_teachers():
            if teacher["username"] == username:
                return teacher
        return None
    
    def get_next_teacher_id(self):
        teachers = self.get_teachers()
        if not teachers:
            return 1
        return max(t["id"] for t in teachers) + 1
    
    # ==================== ADMINS ====================
    def get_admins(self):
        data = self._load_file("admins.json")
        return data.get("admins", [])
    
    def find_admin_by_username(self, username):
        for admin in self.get_admins():
            if admin["username"] == username:
                return admin
        return None
    
    # ==================== COURSES ====================
    def get_courses(self):
        data = self._load_file("courses.json")
        return data.get("courses", [])
    
    def add_course(self, course):
        data = self._load_file("courses.json")
        data["courses"].append(course)
        self._save_file("courses.json", data)
    
    def update_course(self, course_id, updated_data):
        data = self._load_file("courses.json")
        for i, course in enumerate(data["courses"]):
            if course["id"] == course_id:
                data["courses"][i].update(updated_data)
                self._save_file("courses.json", data)
                return True
        return False
    
    def delete_course(self, course_id):
        data = self._load_file("courses.json")
        data["courses"] = [c for c in data["courses"] if c["id"] != course_id]
        self._save_file("courses.json", data)
    
    def get_next_course_id(self):
        courses = self.get_courses()
        if not courses:
            return 1
        return max(c["id"] for c in courses) + 1
    
    # ==================== TASKS ====================
    def get_tasks(self):
        data = self._load_file("tasks.json")
        return data.get("tasks", [])
    
    def add_task(self, task):
        data = self._load_file("tasks.json")
        data["tasks"].append(task)
        self._save_file("tasks.json", data)
    
    def get_next_task_id(self):
        tasks = self.get_tasks()
        if not tasks:
            return 1
        return max(t["id"] for t in tasks) + 1
    
    # ==================== TESTS ====================
    def get_tests(self):
        data = self._load_file("tests.json")
        return data.get("tests", [])
    
    def add_test(self, test):
        data = self._load_file("tests.json")
        data["tests"].append(test)
        self._save_file("tests.json", data)
    
    def get_next_test_id(self):
        tests = self.get_tests()
        if not tests:
            return 1
        return max(t["id"] for t in tests) + 1
    
    # ==================== GRADES ====================
    def get_grades(self):
        data = self._load_file("grades.json")
        return data.get("grades", [])
    
    def add_grade(self, grade):
        data = self._load_file("grades.json")
        data["grades"].append(grade)
        self._save_file("grades.json", data)
    
    def update_grade(self, grade_id, updated_data):
        data = self._load_file("grades.json")
        for i, grade in enumerate(data["grades"]):
            if grade["id"] == grade_id:
                data["grades"][i].update(updated_data)
                self._save_file("grades.json", data)
                return True
        return False
    
    def get_next_grade_id(self):
        grades = self.get_grades()
        if not grades:
            return 1
        return max(g["id"] for g in grades) + 1
    
    # ==================== MESSAGES ====================
    def get_messages(self):
        data = self._load_file("messages.json")
        return data.get("messages", [])
    
    def add_message(self, message):
        data = self._load_file("messages.json")
        data["messages"].append(message)
        self._save_file("messages.json", data)
    
    def get_next_message_id(self):
        messages = self.get_messages()
        if not messages:
            return 1
        return max(m["id"] for m in messages) + 1
    
    # ==================== UNIVERSAL ====================
    def find_user_by_username(self, username):
        admin = self.find_admin_by_username(username)
        if admin:
            return admin
        
        student = self.find_student_by_username(username)
        if student:
            return student
        
        teacher = self.find_teacher_by_username(username)
        if teacher:
            return teacher
        
        return None
    
    def update_user(self, user_id, updated_data, role):
        if role == "student":
            return self.update_student(user_id, updated_data)
        elif role == "teacher":
            return self.update_teacher(user_id, updated_data)
        return False
