import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from db import connect_db, register_user, validate_user, save_student_data

connect_db()

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x800")

        self.bg_img = Image.open("background.png").resize((1000, 800))
        self.bg_photo = ImageTk.PhotoImage(self.bg_img)
        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.frame = tk.Frame(self.root, bg="#ffffff", bd=5)
        self.frame.pack(pady=60)

        self.init_login_ui()

    def clear_frame(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    def init_login_ui(self):
        self.clear_frame()

        tk.Label(self.frame, text="Login Form", font=("Helvetica", 24, "bold"),
                 fg="#ff5733", bg="white").pack(pady=20)

        tk.Label(self.frame, text="Username", font=("Helvetica", 14),
                 fg="#444444", bg="white").pack(pady=5)
        self.username_entry = tk.Entry(self.frame, font=("Helvetica", 14))
        self.username_entry.pack(pady=5)

        tk.Label(self.frame, text="Password", font=("Helvetica", 14),
                 fg="#444444", bg="white").pack(pady=5)
        self.password_entry = tk.Entry(self.frame, show="*", font=("Helvetica", 14))
        self.password_entry.pack(pady=5)

        tk.Button(self.frame, text="Login", bg="#4CAF50", fg="#FFE4C4",
                  font=("Helvetica", 14), command=self.login_user).pack(pady=10)

        tk.Button(self.frame, text="Register", bg="#2196F3", fg="white",
                  font=("Helvetica", 14), command=self.init_register_ui).pack(pady=5)

    def init_register_ui(self):
        self.clear_frame()

        tk.Label(self.frame, text="Register", font=("Helvetica", 24, "bold"),
                 fg="#ff6600", bg="white").pack(pady=20)

        tk.Label(self.frame, text="Username", font=("Arial", 14),
                 fg="#333333", bg="white").pack()
        self.reg_user = tk.Entry(self.frame, font=("Arial", 12))
        self.reg_user.pack(pady=5)

        tk.Label(self.frame, text="Password", font=("Arial", 14),
                 fg="#333333", bg="white").pack()
        self.reg_pass = tk.Entry(self.frame, show="*", font=("Arial", 12))
        self.reg_pass.pack(pady=5)

        tk.Button(self.frame, text="Create Account", bg="#ff9900", fg="white",
                  font=("Arial", 14), command=self.register_user).pack(pady=10)

        tk.Button(self.frame, text="Back to Login", bg="#cccccc", fg="black",
                  font=("Arial", 12), command=self.init_login_ui).pack(pady=5)

    def login_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if validate_user(username, password):
            self.logged_in_user = username
            self.load_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def register_user(self):
        username = self.reg_user.get()
        password = self.reg_pass.get()
        if register_user(username, password):
            messagebox.showinfo("Success", "Account created successfully!")
            self.init_login_ui()
        else:
            messagebox.showerror("Error", "Username already exists.")

    def load_dashboard(self):
        self.clear_frame()
        self.frame.config(bg="#f0f8ff")

        tk.Label(self.frame, text=f"Welcome, {self.logged_in_user}",
                 font=("Helvetica", 20, "bold"), fg="#1e90ff", bg="#f0f8ff").pack(pady=20)

        label_frame = tk.Frame(self.frame, bg="#f0f8ff")

        # Student ID
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Student ID", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.student_id = tk.Entry(field_frame, font=("Arial", 12))
        self.student_id.pack(side="left", padx=10)

        # Age
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Student Age", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.age = tk.Spinbox(field_frame, from_=18, to=100, font=("Arial", 12))
        self.age.pack(side="left", padx=10)

        # Mobile
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Mobile Number", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.mobile = tk.Entry(field_frame, font=("Arial", 12))
        self.mobile.pack(side="left", padx=10)

        # Gender
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Gender", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.gender_var = tk.StringVar()
        tk.Radiobutton(field_frame, text="Male", variable=self.gender_var, value="Male",
                       font=("Arial", 12), bg="#f0f8ff").pack(side="left", padx=10)
        tk.Radiobutton(field_frame, text="Female", variable=self.gender_var, value="Female",
                       font=("Arial", 12), bg="#f0f8ff").pack(side="left", padx=10)

        # Departments
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Departments", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.dept_vars = {"CSE": tk.IntVar(), "ECE": tk.IntVar(), "IT": tk.IntVar()}
        for dept in self.dept_vars:
            tk.Checkbutton(field_frame, text=dept, variable=self.dept_vars[dept],
                           font=("Arial", 12), bg="#f0f8ff").pack(side="left", padx=10)

        # Course
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Course", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.course_var = tk.StringVar(value="Select Course")
        courses = ["Python", "Java", "C++", "JavaScript"]
        course_menu = tk.OptionMenu(field_frame, self.course_var, *courses)
        course_menu.config(font=("Arial", 12))
        course_menu.pack(side="left", padx=10)

        # Address
        field_frame = tk.Frame(label_frame, bg="#f0f8ff")
        field_frame.pack(pady=5)
        tk.Label(field_frame, text="Student Address", font=("Arial", 14), bg="#f0f8ff").pack(side="left", padx=10)
        self.address = tk.Text(field_frame, height=3, width=30, font=("Arial", 12))
        self.address.pack(side="left", padx=10)

        label_frame.pack(pady=20)

        # Buttons
        button_frame = tk.Frame(self.frame, bg="#f0f8ff")
        button_frame.pack(pady=15)
        tk.Button(button_frame, text="Submit", bg="#32cd32", fg="white",
                  font=("Arial", 14, "bold"), command=self.submit_student_data).pack(side="left", padx=10)
        tk.Button(button_frame, text="Logout", bg="#ff6347", fg="white",
                  font=("Arial", 14, "bold"), command=self.init_login_ui).pack(side="left", padx=10)

    def submit_student_data(self):
        student_id = self.student_id.get()
        age = self.age.get()
        mobile = self.mobile.get()
        gender = self.gender_var.get()
        departments = ', '.join([dept for dept, var in self.dept_vars.items() if var.get() == 1])
        course = self.course_var.get()
        address = self.address.get("1.0", tk.END).strip()

        if not all([student_id, age, mobile, gender, departments, course, address]):
            messagebox.showerror("Error", "All fields are required.")
            return

        save_student_data(self.logged_in_user, student_id, age, mobile, gender, departments, course, address)
        messagebox.showinfo("Success", "Student data saved successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()