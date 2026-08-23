import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# 1. الدالة المسؤولة عن منطق حساب المكافأة عند الضغط على الزر
def calculate_bonus():
    try:
        # جلب البيانات من عناصر الواجهة وتنظيفها
        name = entry_name.get().strip().capitalize()
        performance = combo_performance.get()
        job_type = combo_job.get()
        
        # التأكد من إدخال سنوات الخبرة بشكل صحيح كعدد صحيح
        experience_year = int(entry_exp.get())
        
        if experience_year < 0:
            messagebox.showerror("خطأ", "لا يمكن أن تكون سنوات الخبرة بالسالب!")
            return

        # تطبيق شروط كودك السابقة تماماً
        if experience_year < 1:
            result_text = "لا توجد مكافأة خبرة"
        elif 1 <= experience_year <= 5:
            if performance == "Excellent":
                if job_type == "FT": 
                    result_text = "نسبة مكافأة الخبرة هي 10%"
                elif job_type == "PT":
                    result_text = "نسبة مكافأة الخبرة هي 5%"
            elif performance == "Good":
                result_text = "نسبة مكافأة الخبرة هي 3%"
            elif performance == "Fair":
                result_text = "لا توجد مكافأة خبرة"
            else:
                result_text = "تقييم أداء غير صحيح"     
        elif experience_year > 5:
            if performance == "Excellent":
                if job_type == "FT": 
                    result_text = "نسبة مكافأة الخبرة هي 20%"
                elif job_type == "PT":
                    result_text = "نسبة مكافأة الخبرة هي 10%"
            elif performance == "Good":
                result_text = "نسبة مكافأة الخبرة هي 7%"
            elif performance == "Fair":
                result_text = "نسبة مكافأة الخبرة هي 2%"
            else:
                result_text = "تقييم أداء غير صحيح"

        # عرض النتيجة على واجهة البرنامج
        label_result.config(text=f"الموظف: {name}\n{result_text}", fg="green")

    except ValueError:
        messagebox.showerror("خطأ في الإدخال", "الرجاء إدخال رقم صحيح لسنوات الخبرة!")

# 2. بناء وتصميم نافذة البرنامج الرئيسية
root = tk.Tk()
root.title("نظام حساب مكافآت الموظفين")
root.geometry("400x350")

# إضافة عناصر الواجهة وترتيبها
tk.Label(root, text="اسم الموظف:").pack(pady=5)
entry_name = tk.Entry(root, width=30)
entry_name.pack()

tk.Label(root, text="تقييم الأداء:").pack(pady=5)
combo_performance = ttk.Combobox(root, values=["Excellent", "Good", "Fair"], state="readonly", width=27)
combo_performance.pack()

tk.Label(root, text="نوع الدوام:").pack(pady=5)
combo_job = ttk.Combobox(root, values=["FT", "PT"], state="readonly", width=27)
combo_job.pack()

tk.Label(root, text="سنوات الخبرة:").pack(pady=5)
entry_exp = tk.Entry(root, width=30)
entry_exp.pack()

# زر الحساب
btn_calculate = tk.Button(root, text="احسب المكافأة", command=calculate_bonus, bg="#4CAF50", fg="white", width=20)
btn_calculate.pack(pady=20)

# نص عرض النتيجة
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"))
label_result.pack(pady=10)

# تشغيل النافذة باستمرار
root.mainloop()