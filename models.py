from termcolor import colored
from datetime import datetime

class User:
    def __init__(self, user_id, username, password, full_name, role):
        self.id = user_id
        self.username = username
        self.password = password
        self.full_name = full_name
        self.role = role
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "password": self.password,
            "full_name": self.full_name,
            "role": self.role,
            "created_at": self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        if data["role"] == "student":
            return Student.from_dict(data)
        elif data["role"] == "teacher":
            return Teacher.from_dict(data)
        elif data["role"] == "admin":
            return Admin.from_dict(data)
        return None


class Admin(User):
    def __init__(self, user_id, username, password, full_name):
        super().__init__(user_id, username, password, full_name, "admin")
    
    @staticmethod
    def from_dict(data):
        admin = Admin(
            data["id"],
            data["username"],
            data["password"],
            data["full_name"]
        )
        admin.created_at = data.get("created_at", "")
        return admin
    
    def view_all_students(self, db):
        students = db.get_students()
        
        if not students:
            print(colored("\n📭 Talabalar mavjud emas.", "yellow"))
            return
        
        print(colored("\n" + "="*60, "cyan"))
        print(colored("👨‍🎓 BARCHA TALABALAR", "cyan", attrs=["bold"]))
        print(colored("="*60, "cyan"))
        
        for s in students:
            print(f"\n  ID: {s['id']}")
            print(f"  👤 Ism: {colored(s['full_name'], 'green')}")
            print(f"  📧 Username: @{s['username']}")
            print(f"  👥 Guruh: {s.get('group', 'N/A')}")
            print(colored("  " + "-"*40, "grey"))
    
    def view_all_teachers(self, db):
        teachers = db.get_teachers()
        
        if not teachers:
            print(colored("\n📭 O'qituvchilar mavjud emas.", "yellow"))
            return
        
        print(colored("\n" + "="*60, "magenta"))
        print(colored("👨‍🏫 BARCHA O'QITUVCHILAR", "magenta", attrs=["bold"]))
        print(colored("="*60, "magenta"))
        
        for t in teachers:
            print(f"\n  ID: {t['id']}")
            print(f"  👤 Ism: {colored(t['full_name'], 'green')}")
            print(f"  📧 Username: @{t['username']}")
            print(f"  📚 Fan: {t.get('subject', 'N/A')}")
            print(colored("  " + "-"*40, "grey"))
    
    def add_student(self, db):
        print(colored("\n➕ YANGI TALABA QO'SHISH", "cyan", attrs=["bold"]))
        
        full_name = input(colored("👤 To'liq ism: ", "white"))
        username = input(colored("📧 Username: ", "white"))
        
        if db.find_user_by_username(username):
            print(colored("\n❌ Bu username allaqachon mavjud!", "red"))
            return
        
        password = input(colored("🔑 Parol: ", "white"))
        group = input(colored("👥 Guruh: ", "white"))
        
        student = Student(db.get_next_student_id(), username, password, full_name, group)
        db.add_student(student.to_dict())
        
        print(colored("\n✅ Talaba muvaffaqiyatli qo'shildi!", "green"))
    
    def add_teacher(self, db):
        print(colored("\n➕ YANGI O'QITUVCHI QO'SHISH", "magenta", attrs=["bold"]))
        
        full_name = input(colored("👤 To'liq ism: ", "white"))
        username = input(colored("📧 Username: ", "white"))
        
        if db.find_user_by_username(username):
            print(colored("\n❌ Bu username allaqachon mavjud!", "red"))
            return
        
        password = input(colored("🔑 Parol: ", "white"))
        subject = input(colored("📚 Fan: ", "white"))
        
        teacher = Teacher(db.get_next_teacher_id(), username, password, full_name, subject)
        db.add_teacher(teacher.to_dict())
        
        print(colored("\n✅ O'qituvchi muvaffaqiyatli qo'shildi!", "green"))
    
    def delete_student(self, db):
        self.view_all_students(db)
        
        try:
            student_id = int(input(colored("\n🗑️ O'chirish uchun talaba ID: ", "red")))
            db.delete_student(student_id)
            print(colored("\n✅ Talaba o'chirildi!", "green"))
        except ValueError:
            print(colored("\n❌ Noto'g'ri ID!", "red"))
    
    def delete_teacher(self, db):
        self.view_all_teachers(db)
        
        try:
            teacher_id = int(input(colored("\n🗑️ O'chirish uchun o'qituvchi ID: ", "red")))
            db.delete_teacher(teacher_id)
            print(colored("\n✅ O'qituvchi o'chirildi!", "green"))
        except ValueError:
            print(colored("\n❌ Noto'g'ri ID!", "red"))
    
    def add_course(self, db):
        print(colored("\n📚 YANGI KURS QO'SHISH", "cyan", attrs=["bold"]))
        
        name = input(colored("📖 Kurs nomi: ", "white"))
        
        course = {
            "id": db.get_next_course_id(),
            "name": name,
            "teacher_id": None
        }
        
        db.add_course(course)
        print(colored("\n✅ Kurs muvaffaqiyatli qo'shildi!", "green"))
    
    def view_courses(self, db):
        courses = db.get_courses()
        
        print(colored("\n" + "="*50, "blue"))
        print(colored("📚 BARCHA KURSLAR", "blue", attrs=["bold"]))
        print(colored("="*50, "blue"))
        
        for c in courses:
            print(f"\n  ID: {c['id']}")
            print(f"  📖 Nomi: {colored(c['name'], 'green')}")
            print(colored("  " + "-"*30, "grey"))
    
    def view_statistics(self, db):
        students = db.get_students()
        teachers = db.get_teachers()
        courses = db.get_courses()
        grades = db.get_grades()
        
        print(colored("\n" + "="*50, "yellow"))
        print(colored("📊 STATISTIKA", "yellow", attrs=["bold"]))
        print(colored("="*50, "yellow"))
        
        print(f"\n  👨‍🎓 Talabalar soni: {colored(str(len(students)), 'cyan')}")
        print(f"  👨‍🏫 O'qituvchilar soni: {colored(str(len(teachers)), 'magenta')}")
        print(f"  📚 Kurslar soni: {colored(str(len(courses)), 'blue')}")
        print(f"  💯 Baholar soni: {colored(str(len(grades)), 'green')}")


class Student(User):
    def __init__(self, user_id, username, password, full_name, group=None):
        super().__init__(user_id, username, password, full_name, "student")
        self.group = group
        self.enrolled_courses = []
    
    def to_dict(self):
        data = super().to_dict()
        data["group"] = self.group
        data["enrolled_courses"] = self.enrolled_courses
        return data
    
    @staticmethod
    def from_dict(data):
        student = Student(
            data["id"],
            data["username"],
            data["password"],
            data["full_name"],
            data.get("group")
        )
        student.enrolled_courses = data.get("enrolled_courses", [])
        student.created_at = data.get("created_at", "")
        return student
    
    def view_grades(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id]
        
        if not my_grades:
            print(colored("\n📊 Sizda hali baholar yo'q.", "yellow"))
            return
        
        print(colored("\n" + "="*60, "cyan"))
        print(colored("📊 SIZNING BAHOLARINGIZ", "cyan", attrs=["bold"]))
        print(colored("="*60, "cyan"))
        
        courses = db.get_courses()
        course_dict = {c["id"]: c["name"] for c in courses}
        
        for grade in my_grades:
            course_name = course_dict.get(grade["course_id"], "Noma'lum")
            status = grade.get("status", "kutilmoqda")
            
            status_color = "yellow"
            if status == "tekshirilgan":
                status_color = "green"
            elif status == "tekshirilmagan":
                status_color = "red"
            
            print(f"\n📚 Kurs: {colored(course_name, 'blue')}")
            print(f"   📝 Turi: {grade['type']}")
            print(f"   💯 Ball: {colored(str(grade['score']), 'green', attrs=['bold'])}")
            print(f"   📋 Status: {colored(status, status_color)}")
    
    def view_grades_by_course(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id]
        courses = db.get_courses()
        
        print(colored("\n📚 KURS BO'YICHA BAHOLAR", "cyan", attrs=["bold"]))
        
        for course in courses:
            course_grades = [g for g in my_grades if g["course_id"] == course["id"]]
            if course_grades:
                total = sum(g["score"] for g in course_grades)
                avg = total / len(course_grades)
                print(f"\n🎓 {course['name']}: O'rtacha ball - {colored(f'{avg:.1f}', 'green')}")
    
    def view_grades_by_task(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id and g["type"] == "vazifa"]
        
        print(colored("\n📝 VAZIFA BO'YICHA BAHOLAR", "cyan", attrs=["bold"]))
        
        if not my_grades:
            print(colored("Vazifa baholari yo'q.", "yellow"))
            return
        
        for grade in my_grades:
            print(f"   💯 Ball: {colored(str(grade['score']), 'green')}")
    
    def view_grades_by_test(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id and g["type"] == "test"]
        
        print(colored("\n📋 TEST BO'YICHA BAHOLAR", "cyan", attrs=["bold"]))
        
        if not my_grades:
            print(colored("Test baholari yo'q.", "yellow"))
            return
        
        for grade in my_grades:
            print(f"   💯 Ball: {colored(str(grade['score']), 'green')}")
    
    def view_total_score(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id]
        
        if not my_grades:
            print(colored("\nUmumiy ball: 0", "yellow"))
            return
        
        total = sum(g["score"] for g in my_grades)
        print(colored(f"\n🏆 UMUMIY BALL: {total}", "green", attrs=["bold"]))
    
    def view_average_score(self, db):
        grades = db.get_grades()
        my_grades = [g for g in grades if g["student_id"] == self.id]
        
        if not my_grades:
            print(colored("\nO'rtacha ball: 0", "yellow"))
            return
        
        avg = sum(g["score"] for g in my_grades) / len(my_grades)
        print(colored(f"\n📊 O'RTACHA BALL: {avg:.2f}", "green", attrs=["bold"]))


class Teacher(User):
    def __init__(self, user_id, username, password, full_name, subject=None):
        super().__init__(user_id, username, password, full_name, "teacher")
        self.subject = subject
        self.courses = []
    
    def to_dict(self):
        data = super().to_dict()
        data["subject"] = self.subject
        data["courses"] = self.courses
        return data
    
    @staticmethod
    def from_dict(data):
        teacher = Teacher(
            data["id"],
            data["username"],
            data["password"],
            data["full_name"],
            data.get("subject")
        )
        teacher.courses = data.get("courses", [])
        teacher.created_at = data.get("created_at", "")
        return teacher
    
    def add_task(self, db):
        print(colored("\n📝 YANGI VAZIFA QO'SHISH", "cyan", attrs=["bold"]))
        
        courses = db.get_courses()
        print("\nMavjud kurslar:")
        for course in courses:
            print(f"  {course['id']}. {course['name']}")
        
        try:
            course_id = int(input(colored("\nKurs ID: ", "yellow")))
            title = input(colored("Vazifa nomi: ", "yellow"))
            description = input(colored("Tavsif: ", "yellow"))
            max_score = int(input(colored("Maksimal ball: ", "yellow")))
            
            task = {
                "id": db.get_next_task_id(),
                "course_id": course_id,
                "teacher_id": self.id,
                "title": title,
                "description": description,
                "max_score": max_score,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            db.add_task(task)
            print(colored("\n✅ Vazifa muvaffaqiyatli qo'shildi!", "green"))
        except ValueError:
            print(colored("\n❌ Xato: Noto'g'ri qiymat kiritildi!", "red"))
    
    def add_test(self, db):
        print(colored("\n📋 YANGI TEST QO'SHISH", "cyan", attrs=["bold"]))
        
        courses = db.get_courses()
        print("\nMavjud kurslar:")
        for course in courses:
            print(f"  {course['id']}. {course['name']}")
        
        try:
            course_id = int(input(colored("\nKurs ID: ", "yellow")))
            title = input(colored("Test nomi: ", "yellow"))
            questions_count = int(input(colored("Savollar soni: ", "yellow")))
            max_score = int(input(colored("Maksimal ball: ", "yellow")))
            
            test = {
                "id": db.get_next_test_id(),
                "course_id": course_id,
                "teacher_id": self.id,
                "title": title,
                "questions_count": questions_count,
                "max_score": max_score,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            db.add_test(test)
            print(colored("\n✅ Test muvaffaqiyatli qo'shildi!", "green"))
        except ValueError:
            print(colored("\n❌ Xato: Noto'g'ri qiymat kiritildi!", "red"))
    
    def grade_student(self, db):
        print(colored("\n💯 BAHO QO'YISH", "cyan", attrs=["bold"]))
        
        students = db.get_students()
        
        if not students:
            print(colored("\nTalabalar mavjud emas!", "yellow"))
            return
        
        print("\nTalabalar ro'yxati:")
        for s in students:
            print(f"  {s['id']}. {s['full_name']} (@{s['username']})")
        
        try:
            student_id = int(input(colored("\nTalaba ID: ", "yellow")))
            
            courses = db.get_courses()
            print("\nKurslar:")
            for course in courses:
                print(f"  {course['id']}. {course['name']}")
            
            course_id = int(input(colored("Kurs ID: ", "yellow")))
            
            print("\nBaho turi:")
            print("  1. Vazifa")
            print("  2. Test")
            grade_type = input(colored("Tanlang (1/2): ", "yellow"))
            grade_type = "vazifa" if grade_type == "1" else "test"
            
            score = int(input(colored("Ball: ", "yellow")))
            
            grade = {
                "id": db.get_next_grade_id(),
                "student_id": student_id,
                "course_id": course_id,
                "teacher_id": self.id,
                "type": grade_type,
                "score": score,
                "status": "tekshirilgan",
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            db.add_grade(grade)
            print(colored("\n✅ Baho muvaffaqiyatli qo'yildi!", "green"))
        except ValueError:
            print(colored("\n❌ Xato: Noto'g'ri qiymat kiritildi!", "red"))
    
    def view_results(self, db):
        print(colored("\n📊 NATIJALAR", "cyan", attrs=["bold"]))
        
        grades = db.get_grades()
        teacher_grades = [g for g in grades if g.get("teacher_id") == self.id]
        
        if not teacher_grades:
            print(colored("\nHali baholar yo'q.", "yellow"))
            return
        
        print("\n" + "-"*50)
        print(colored("Jarayondagi:", "yellow"))
        in_progress = [g for g in teacher_grades if g.get("status") == "jarayonda"]
        print(f"  Soni: {len(in_progress)}")
        
        print(colored("\nTekshirilgan:", "green"))
        checked = [g for g in teacher_grades if g.get("status") == "tekshirilgan"]
        print(f"  Soni: {len(checked)}")
        
        print(colored("\nTekshirilmagan:", "red"))
        unchecked = [g for g in teacher_grades if g.get("status") == "tekshirilmagan"]
        print(f"  Soni: {len(unchecked)}")
    
    def send_message(self, db):
        print(colored("\n💬 GURUHGA XABAR YUBORISH", "cyan", attrs=["bold"]))
        
        message_text = input(colored("Xabar matni: ", "yellow"))
        
        message = {
            "id": db.get_next_message_id(),
            "sender_id": self.id,
            "sender_name": self.full_name,
            "text": message_text,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        db.add_message(message)
        print(colored("\n✅ Xabar yuborildi!", "green"))
    
    def update_profile(self, db):
        print(colored("\n✏️ PROFILNI TAHRIRLASH", "cyan", attrs=["bold"]))
        
        new_name = input(colored("Yangi ism (o'zgarishsiz qoldirish uchun Enter): ", "yellow"))
        if new_name:
            self.full_name = new_name
            db.update_user(self.id, {"full_name": new_name}, "teacher")
            print(colored("\n✅ Ma'lumot yangilandi!", "green"))
        else:
            print(colored("\nℹ️ O'zgarish kiritilmadi.", "yellow"))
