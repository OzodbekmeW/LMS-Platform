from termcolor import colored
import os
from models import Student, Teacher, Admin

class Auth:
    
    def __init__(self, db):
        self.db = db
        self.current_user = None
    
    def clear_screen(self):
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def display_welcome(self):
        self.clear_screen()
        print(colored("\n" + "="*60, "cyan"))
        print(colored("🎓 O'QUV BOSHQARISH TIZIMI (LMS)", "cyan", attrs=["bold"]))
        print(colored("="*60, "cyan"))
        print(colored("\n1. Tizimga kirish (Login)", "white"))
        print(colored("2. Ro'yxatdan o'tish (Sign Up)", "white"))
        print(colored("0. Chiqish", "red"))
    
    def login(self):
        print(colored("\n" + "-"*40, "yellow"))
        print(colored("🔐 TIZIMGA KIRISH", "yellow", attrs=["bold"]))
        print(colored("-"*40, "yellow"))
        
        username = input(colored("\n👤 Username: ", "white"))
        password = input(colored("🔑 Parol: ", "white"))
        
        user_data = self.db.find_user_by_username(username)
        
        if user_data and user_data["password"] == password:
            role = user_data["role"]
            
            if role == "admin":
                self.current_user = Admin.from_dict(user_data)
            elif role == "student":
                self.current_user = Student.from_dict(user_data)
            elif role == "teacher":
                self.current_user = Teacher.from_dict(user_data)
            
            print(colored(f"\n✅ Xush kelibsiz, {self.current_user.full_name}!", "green", attrs=["bold"]))
            return True
        else:
            print(colored("\n❌ Username yoki parol noto'g'ri!", "red"))
            return False
    
    def signup(self):
        print(colored("\n" + "-"*40, "green"))
        print(colored("📝 RO'YXATDAN O'TISH", "green", attrs=["bold"]))
        print(colored("-"*40, "green"))
        
        # Rol tanlash
        print(colored("\n🎭 ROLNI TANLANG:", "cyan", attrs=["bold"]))
        print(colored("  1. Talaba", "white"))
        print(colored("  2. O'qituvchi", "white"))
        
        role_choice = input(colored("\nTanlang (1/2): ", "yellow"))
        
        if role_choice not in ["1", "2"]:
            print(colored("\n❌ Noto'g'ri tanlov!", "red"))
            return False
        
        role = "student" if role_choice == "1" else "teacher"
        
        # Ma'lumotlarni kiritish
        print(colored("\n📋 MA'LUMOTLARNI KIRITING:", "cyan"))
        
        full_name = input(colored("👤 To'liq ism: ", "white"))
        username = input(colored("📧 Username: ", "white"))
        
        # Username tekshirish
        if self.db.find_user_by_username(username):
            print(colored("\n❌ Bu username allaqachon mavjud!", "red"))
            return False
        
        password = input(colored("🔑 Parol: ", "white"))
        password_confirm = input(colored("🔑 Parolni tasdiqlang: ", "white"))
        
        if password != password_confirm:
            print(colored("\n❌ Parollar mos kelmadi!", "red"))
            return False
        
        # User yaratish
        if role == "student":
            group = input(colored("👥 Guruh: ", "white"))
            user_id = self.db.get_next_student_id()
            user = Student(user_id, username, password, full_name, group)
            self.db.add_student(user.to_dict())
            self.current_user = user
        else:
            subject = input(colored("📚 Fan: ", "white"))
            user_id = self.db.get_next_teacher_id()
            user = Teacher(user_id, username, password, full_name, subject)
            self.db.add_teacher(user.to_dict())
            self.current_user = user
        
        print(colored("\n✅ Muvaffaqiyatli ro'yxatdan o'tdingiz!", "green", attrs=["bold"]))
        print(colored(f"➡️ Xush kelibsiz, {full_name}!", "green"))
        
        return True
    
    def logout(self):
        self.current_user = None
        print(colored("\n👋 Tizimdan chiqdingiz. Xayr!", "yellow"))
