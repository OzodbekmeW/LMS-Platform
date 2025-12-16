#!/usr/bin/env python3

from termcolor import colored
import os
from database import Database
from auth import Auth
from menu import AdminMenu, StudentMenu, TeacherMenu, Menu
from models import Admin, Student, Teacher


def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')


def main():
    
    db = Database("data")
    
    auth = Auth(db)
    
    clear_screen()
    while True:
        auth.display_welcome()
        choice = input(colored("\n➤ Tanlang: ", "yellow"))
        
        if choice == "1":
            if auth.login():
                if isinstance(auth.current_user, Admin):
                    admin_menu = AdminMenu(auth.current_user, db)
                    admin_menu.run()
                elif isinstance(auth.current_user, Student):
                    student_menu = StudentMenu(auth.current_user, db)
                    student_menu.run()
                elif isinstance(auth.current_user, Teacher):
                    teacher_menu = TeacherMenu(auth.current_user, db)
                    teacher_menu.run()
                
                auth.logout()
                input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))
        
        elif choice == "2":
            if auth.signup():
                if isinstance(auth.current_user, Student):
                    student_menu = StudentMenu(auth.current_user, db)
                    student_menu.run()
                elif isinstance(auth.current_user, Teacher):
                    teacher_menu = TeacherMenu(auth.current_user, db)
                    teacher_menu.run()
                
                auth.logout()
                input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))
        
        elif choice == "0":
            clear_screen()
            print(colored("""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║   👋  XAYR! YANA KUTAMIZ!  👋                           ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
            """, "green", attrs=["bold"]))
            break
        
        else:
            print(colored("\n❌ Noto'g'ri tanlov! Qaytadan urinib ko'ring.", "red"))
            input(colored("\n⏎ Davom etish uchun Enter bosing...", "grey"))


if __name__ == "__main__":
    main()
