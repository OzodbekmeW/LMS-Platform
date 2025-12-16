from termcolor import colored
import os

class Menu:
    
    @staticmethod
    def clear_screen():
        os.system('clear' if os.name != 'nt' else 'cls')
    
    @staticmethod
    def admin_menu():
        Menu.clear_screen()
        print(colored("\n" + "="*50, "red"))
        print(colored("👑 ADMIN PANELI", "red", attrs=["bold"]))
        print(colored("="*50, "red"))
        print(colored("\n👥 FOYDALANUVCHILAR:", "cyan"))
        print("  1. Barcha talabalar")
        print("  2. Barcha o'qituvchilar")
        print("  3. Talaba qo'shish")
        print("  4. O'qituvchi qo'shish")
        print("  5. Talabani o'chirish")
        print("  6. O'qituvchini o'chirish")
        print(colored("\n📚 KURSLAR:", "cyan"))
        print("  7. Kurslarni ko'rish")
        print("  8. Kurs qo'shish")
        print(colored("\n📊 STATISTIKA:", "cyan"))
        print("  9. Statistika")
        print(colored("\n⬅️  ORQAGA:", "yellow"))
        print("  0. Chiqish")
        print(colored("-"*50, "red"))
    
    @staticmethod
    def student_menu():
        Menu.clear_screen()
        print(colored("\n" + "="*50, "blue"))
        print(colored("👨‍🎓 TALABA PANELI", "blue", attrs=["bold"]))
        print(colored("="*50, "blue"))
        print(colored("\n📝 VAZIFALAR VA TESTLAR:", "cyan"))
        print("  1. Vazifalarni ko'rish")
        print("  2. Testlarni ko'rish")
        print(colored("\n📊 BAHOLAR:", "cyan"))
        print("  3. Barcha baholar")
        print("  4. Kurs bo'yicha")
        print("  5. O'rtacha ball")
        print("  6. Umumiy ball")
        print(colored("\n📨 XABARLAR:", "cyan"))
        print("  7. Xabarlarni ko'rish")
        print(colored("\n⚙️ BOSHQA:", "cyan"))
        print("  8. Profilni tahrirlash")
        print(colored("\n⬅️  ORQAGA:", "yellow"))
        print("  0. Chiqish")
        print(colored("-"*50, "blue"))
    
    @staticmethod
    def teacher_menu():
        Menu.clear_screen()
        print(colored("\n" + "="*50, "magenta"))
        print(colored("👨‍🏫 O'QITUVCHI PANELI", "magenta", attrs=["bold"]))
        print(colored("="*50, "magenta"))
        print(colored("\n📝 VAZIFALAR:", "cyan"))
        print("  1. Vazifa qo'shish")
        print("  2. Test qo'shish")
        print(colored("\n💯 BAHOLASH:", "cyan"))
        print("  3. Baho qo'yish")
        print("  4. Natijalarni ko'rish")
        print(colored("\n💬 XABARLAR:", "cyan"))
        print("  5. Guruhga xabar yuborish")
        print(colored("\n⚙️ TAHRIRLASH:", "cyan"))
        print("  6. Profilni tahrirlash")
        print(colored("\n⬅️  ORQAGA:", "yellow"))
        print("  0. Chiqish")
        print(colored("-"*50, "magenta"))


class AdminMenu:
    
    def __init__(self, admin, db):
        self.admin = admin
        self.db = db
    
    def run(self):
        while True:
            Menu.admin_menu()
            choice = input(colored("\n➤ Tanlang: ", "yellow"))
            
            if choice == "1":
                self.admin.view_all_students(self.db)
            elif choice == "2":
                self.admin.view_all_teachers(self.db)
            elif choice == "3":
                self.admin.add_student(self.db)
            elif choice == "4":
                self.admin.add_teacher(self.db)
            elif choice == "5":
                self.admin.delete_student(self.db)
            elif choice == "6":
                self.admin.delete_teacher(self.db)
            elif choice == "7":
                self.admin.view_courses(self.db)
            elif choice == "8":
                self.admin.add_course(self.db)
            elif choice == "9":
                self.admin.view_statistics(self.db)
            elif choice == "0":
                Menu.clear_screen()
                break
            else:
                print(colored("\n❌ Noto'g'ri tanlov!", "red"))
            
            input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))


class StudentMenu:
    
    def __init__(self, student, db):
        self.student = student
        self.db = db
    
    def run(self):
        while True:
            Menu.student_menu()
            choice = input(colored("\n➤ Tanlang: ", "yellow"))
            
            if choice == "1":
                self.view_tasks()
            elif choice == "2":
                self.view_tests()
            elif choice == "3":
                self.student.view_grades(self.db)
            elif choice == "4":
                self.student.view_grades_by_course(self.db)
            elif choice == "5":
                self.student.view_average_score(self.db)
            elif choice == "6":
                self.student.view_total_score(self.db)
            elif choice == "7":
                self.view_messages()
            elif choice == "8":
                self.edit_profile()
            elif choice == "0":
                Menu.clear_screen()
                break
            else:
                print(colored("\n❌ Noto'g'ri tanlov!", "red"))
            
            input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))
    
    def view_tasks(self):
        tasks = self.db.get_tasks()
        courses = self.db.get_courses()
        course_dict = {c["id"]: c["name"] for c in courses}
        
        if not tasks:
            print(colored("\n📭 Hozircha vazifalar yo'q.", "yellow"))
            return
        
        print(colored("\n" + "="*60, "cyan"))
        print(colored("📝 VAZIFALAR", "cyan", attrs=["bold"]))
        print(colored("="*60, "cyan"))
        
        for task in tasks:
            course_name = course_dict.get(task["course_id"], "Noma'lum")
            print(f"\n  📌 ID: {task['id']}")
            print(f"  📚 Kurs: {colored(course_name, 'blue')}")
            print(f"  📝 Nomi: {colored(task['title'], 'green', attrs=['bold'])}")
            print(f"  📋 Tavsif: {task['description']}")
            print(f"  💯 Maksimal ball: {task['max_score']}")
            print(f"  📅 Qo'shilgan: {task['created_at']}")
            print(colored("  " + "-"*40, "grey"))
    
    def view_tests(self):
        tests = self.db.get_tests()
        courses = self.db.get_courses()
        course_dict = {c["id"]: c["name"] for c in courses}
        
        if not tests:
            print(colored("\n📭 Hozircha testlar yo'q.", "yellow"))
            return
        
        print(colored("\n" + "="*60, "cyan"))
        print(colored("📋 TESTLAR", "cyan", attrs=["bold"]))
        print(colored("="*60, "cyan"))
        
        for test in tests:
            course_name = course_dict.get(test["course_id"], "Noma'lum")
            print(f"\n  📌 ID: {test['id']}")
            print(f"  📚 Kurs: {colored(course_name, 'blue')}")
            print(f"  📝 Nomi: {colored(test['title'], 'green', attrs=['bold'])}")
            print(f"  ❓ Savollar soni: {test['questions_count']}")
            print(f"  💯 Maksimal ball: {test['max_score']}")
            print(f"  📅 Qo'shilgan: {test['created_at']}")
            print(colored("  " + "-"*40, "grey"))
    
    def view_messages(self):
        messages = self.db.get_messages()
        
        if not messages:
            print(colored("\n📭 Xabarlar yo'q.", "yellow"))
            return
        
        print(colored("\n" + "="*50, "cyan"))
        print(colored("📨 XABARLAR", "cyan", attrs=["bold"]))
        print(colored("="*50, "cyan"))
        
        for msg in messages:
            print(f"\n👤 {colored(msg['sender_name'], 'blue')}")
            print(f"📅 {msg['created_at']}")
            print(f"💬 {msg['text']}")
            print("-"*40)
    
    def edit_profile(self):
        print(colored("\n✏️ PROFILNI TAHRIRLASH", "cyan", attrs=["bold"]))
        
        new_name = input(colored("Yangi ism (o'zgarishsiz qoldirish uchun Enter): ", "yellow"))
        if new_name:
            self.student.full_name = new_name
            self.db.update_user(self.student.id, {"full_name": new_name}, "student")
            print(colored("\n✅ Ma'lumot yangilandi!", "green"))
        else:
            print(colored("\nℹ️ O'zgarish kiritilmadi.", "yellow"))


class TeacherMenu:
    
    def __init__(self, teacher, db):
        self.teacher = teacher
        self.db = db
    
    def run(self):
        while True:
            Menu.teacher_menu()
            choice = input(colored("\n➤ Tanlang: ", "yellow"))
            
            if choice == "1":
                self.teacher.add_task(self.db)
            elif choice == "2":
                self.teacher.add_test(self.db)
            elif choice == "3":
                self.teacher.grade_student(self.db)
            elif choice == "4":
                self.teacher.view_results(self.db)
            elif choice == "5":
                self.teacher.send_message(self.db)
            elif choice == "6":
                self.teacher.update_profile(self.db)
            elif choice == "0":
                Menu.clear_screen()
                break
            else:
                print(colored("\n❌ Noto'g'ri tanlov!", "red"))
            
            input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))
