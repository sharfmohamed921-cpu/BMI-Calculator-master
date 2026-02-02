import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import subprocess
import webbrowser
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("HealthSynes BMI")
root.geometry("470x580+300+200")  # حجم النافذة
root.configure(bg="#f0f1f5")  # لون الخلفية
root.resizable(False, False)  # منع تغيير الحجم

# دالة حساب الـ BMI
def BMI():
    try:
        h = float(Height.get())
        w = float(Weight.get())

        # تحويل الطول من سم إلى متر
        m = h / 100
        bmi = round(w / m ** 2, 1)
        label1.config(text=bmi)

        # تحديد حالة الـ BMI
        if bmi < 16:
            label2.config(text="Severely Underweight!")
            label3.config(text="You have a lower weight than the normal body!")
        elif 16 <= bmi < 18.5:
            label2.config(text="Underweight!")
            label3.config(text="You have a lower weight than the normal body!")
        elif 18.5 <= bmi < 25:
            label2.config(text="Normal!")
            label3.config(text="You have a normal body weight. Good job!")
        elif 25 <= bmi < 30:
            label2.config(text="Overweight!")
            label3.config(text="You have a higher weight than the normal body!")
        elif 30 <= bmi < 35:
            label2.config(text="Moderately Obese!")
            label3.config(text="You are in the obese category!")
        elif 35 <= bmi < 40:
            label2.config(text="Severely Obese!")
            label3.config(text="You are in the severely obese category!")
        else:
            label2.config(text="Very Severely Obese!")
            label3.config(text="You are in the very severely obese category!")

        # حفظ البيانات مع التاريخ والوقت
        save_data(bmi, h, w)
    except ValueError:
        messagebox.showerror("Error", "Please enter valid height and weight!")

# دالة لحفظ البيانات في ملف CSV
def save_data(bmi, height, weight):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data = {
        "Timestamp": [timestamp],
        "Username": [username_entry.get()],  # اسم المستخدم
        "Age": [Age.get()],  # العمر
        "Gender": [gender_var.get()],  # النوع
        "Medical Condition": [condition_entry.get()],  # الحالة المرضية
        "Height": [height],
        "Weight": [weight],
        "BMI": [bmi]
    }
    df = pd.DataFrame(data)

    # إذا كان الملف غير موجود، ننشئه
    if not os.path.exists("bmi_data.csv"):
        df.to_csv("bmi_data.csv", index=False)
    else:
        # إذا كان الملف موجودًا، نقرأه ونضيف البيانات الجديدة
        existing_df = pd.read_csv("bmi_data.csv")
        updated_df = pd.concat([existing_df, df], ignore_index=True)
        updated_df.to_csv("bmi_data.csv", index=False)

# دالة لعرض تقرير الرسم البياني
def show_report():
    if not os.path.exists("bmi_data.csv"):
        messagebox.showinfo("No Data", "No BMI data available to show.")
        return

    df = pd.read_csv("bmi_data.csv")
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])

    plt.figure(figsize=(10, 5))
    plt.plot(df['Timestamp'], df['BMI'], marker='o', linestyle='-', color='b')
    plt.title('BMI Over Time')
    plt.xlabel('Timestamp')
    plt.ylabel('BMI')
    plt.grid(True)
    plt.show()

# --------------- أيقونة التطبيق ---------------
image_icon = tk.PhotoImage(file="photoes/icon (1).png")
root.iconphoto(False, image_icon)

# -------------- صورة الخلفية العلوية ----------------
top = tk.PhotoImage(file="photoes/top .png")
top_image = tk.Label(root, image=top, background="#f0f1f5")
top_image.place(x=-10, y=-10)

# ------------- صندوق أسفل النافذة -------------
tk.Label(root, width=80, height=18, bg="lightblue").pack(side=tk.BOTTOM)

# -------------- ثلاثة مربعات (Boxes) ----------------
box_image = Image.open("photoes/box.png")
resized_box = box_image.resize((120, 120))  # تصغير حجم الصورة
box = ImageTk.PhotoImage(resized_box)

box1 = tk.Label(root, image=box, bg="#f0f1f5")
box1.place(x=20, y=70)

box2 = tk.Label(root, image=box, bg="#f0f1f5")
box2.place(x=160, y=70)

box3 = tk.Label(root, image=box, bg="#f0f1f5")
box3.place(x=300, y=70)

# -------------- صورة الميزان (Scale) ----------------
scale = tk.PhotoImage(file="photoes/scale (1).png")
tk.Label(root, image=scale, bg="lightblue").place(x=20, y=310)

# ##################### بكرة الطول (Height Slider) ###################
current_value = tk.DoubleVar()

def get_current_value():
    return '{: .2f}'.format(current_value.get())

def slider_changed(event):
    Height.set(get_current_value())
    size = int(float(get_current_value()))
    img = Image.open("photoes/man (1).png")
    resized_image = img.resize((50, 10 + size))
    photo2 = ImageTk.PhotoImage(resized_image)
    secondimage.config(image=photo2)
    secondimage.place(x=7, y=550 - size)
    secondimage.image = photo2

# تكوين البكرة
style = ttk.Style()
style.configure("TScale", background="White")
slider = ttk.Scale(root, from_=0, to=220, orient='horizontal', style="TScale",
                   command=slider_changed, variable=current_value)
slider.place(x=30, y=155)

# ##################### بكرة الوزن (Weight Slider) ###################
current_value2 = tk.DoubleVar()

def get_current_value2():
    return '{: .2f}'.format(current_value2.get())

def slider_changed2(event):
    Weight.set(get_current_value2())

# تكوين البكرة
style2 = ttk.Style()
style2.configure("TScale", background="White")
slider2 = ttk.Scale(root, from_=0, to=220, orient='horizontal', style="TScale",
                    command=slider_changed2, variable=current_value2)
slider2.place(x=170, y=155)

# ##################### بكرة العمر (Age Slider) ###################
current_value3 = tk.DoubleVar()

def get_current_value3():
    return '{: .2f}'.format(current_value3.get())

def slider_changed3(event):
    Age.set(get_current_value3())

# تكوين البكرة
style3 = ttk.Style()
style3.configure("TScale", background="White")
slider3 = ttk.Scale(root, from_=0, to=100, orient='horizontal', style="TScale",
                    command=slider_changed3, variable=current_value3)
slider3.place(x=315, y=155)  # وضع البكرة داخل البوكس الثالث

# -------------- حقول الإدخال (Entry Boxes) ----------------
Height = tk.StringVar()
Weight = tk.StringVar()
Age = tk.StringVar()

height_entry = tk.Entry(root, textvariable=Height, width=4, font='arial 20', bg="#fff", fg="#000", bd=0, justify=tk.CENTER)
height_entry.place(x=50, y=120)
Height.set(get_current_value())

weight_entry = tk.Entry(root, textvariable=Weight, width=4, font='arial 20', bg="#fff", fg="#000", bd=0, justify=tk.CENTER)
weight_entry.place(x=190, y=120)

age_entry = tk.Entry(root, textvariable=Age, width=4, font='arial 20', bg="#fff", fg="#000", bd=0, justify=tk.CENTER)
age_entry.place(x=330, y=120)

# -------------- حقول الإدخال الجديدة (New Entry Boxes) ----------------
username_label = tk.Label(root, text="Username", fg="#292C34", font=("Helvetica", 15, "bold italic"))
username_label.place(x=20, y=200)

username_entry = tk.Entry(root, width=20, font='arial 12', bg="#fff", fg="#000", bd=0, justify=tk.CENTER)
username_entry.place(x=20, y=230)

# -------------- النوع والحالة المرضية (Gender and Medical Condition) ----------------
tk.Label(root, text="Gender", fg="#292C34", font=("Helvetica", 15, "bold italic")).place(x=20, y=252)
gender_var = tk.StringVar(value="Male")
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male", bg="#f0f1f5").place(x=20, y=275)
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female", bg="#f0f1f5").place(x=100, y=275)

tk.Label(root, text="Medical Condition", fg="#292C34", font=("Helvetica", 15, "bold italic")).place(x=200, y=252)
condition_entry = tk.Entry(root, width=30, font='arial 12', bg="#fff", fg="#000", bd=0, justify=tk.CENTER)
condition_entry.place(x=200, y=282)

# -------------- صورة الرجل (Man Image) ----------------
secondimage = tk.Label(root, bg="lightblue")
secondimage.place(x=100, y=530)

# -------------- زر الحساب (Calculate Button) ----------------
tk.Button(root, text="Calculate", width=15, height=2, font="arial 10 bold", bg="#1f6e68", fg="white", command=BMI).place(x=280, y=340)

# -------------- نتائج الـ BMI ----------------
label1 = tk.Label(root, font="arial 60 bold", bg="lightblue", fg="#fff")
label1.place(x=125, y=305)

label2 = tk.Label(root, font="arial 20 bold", bg="lightblue", fg="#3b3a3a")
label2.place(x=200, y=400)

label3 = tk.Label(root, font="arial 10 bold", bg="lightblue", fg="#fff")
label3.place(x=150, y=450)

# -------------- عناوين الحقول (Labels) ----------------
label4 = tk.Label(root, text="Height", fg="#292C34", font=("Helvetica", 15, "bold italic"))
label4.place(x=50, y=85)

label4 = tk.Label(root, text="Weight", fg="#292C34", font=("Helvetica", 15, "bold italic"))
label4.place(x=190, y=85)

label4 = tk.Label(root, text="Age", fg="#292C34", font=("Helvetica", 15, "bold italic"))
label4.place(x=340, y=85)

# ------------------ زر تسجيل الدخول (Log In Button) ------------------
tk.Button(root, text="Log In", width=8, height=1, font="arial 10 bold", bg="#1f6e68", fg="white").place(x=370, y=10)

# ------------------ الأزرار الإضافية (Additional Buttons) ------------------
tk.Button(root, text="Search Food", width=10, height=2, font="arial 10 bold", bg="#1f6e68", fg="white",
          command=lambda: subprocess.Popen(["python", "searshFood.py"])).place(x=320, y=500)
tk.Button(root, text="QA", width=10, height=2, font="arial 10 bold", bg="#1f6e68", fg="white",
          command=lambda: webbrowser.open("QA.html")).place(x=200, y=500)
tk.Button(root, text="Website", width=10, height=2, font="arial 10 bold", bg="#1f6e68", fg="white",
          command=lambda: webbrowser.open("index.html")).place(x=80, y=500)

# ------------------ زر عرض التقرير (Show Report Button) ------------------
tk.Button(root, text="Show Report", width=10, height=2, font="arial 10 bold", bg="#1f6e68", fg="white", command=show_report).place(x=200, y=550)

# تشغيل النافذة
root.mainloop()