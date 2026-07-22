 # Eng Mohanned Amer  
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3

# Code By Eng Mohanned Amer    
con = sqlite3.connect("MyHospital.db")
cur = con.cursor()

#  Creating Tables

# Create patients Table
cur.execute("""
CREATE TABLE IF NOT EXISTS patients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Create doctors Table
cur.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    job TEXT,
    specialty TEXT
)
""")

# Create rooms Table
cur.execute("""
CREATE TABLE IF NOT EXISTS rooms(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_number TEXT NOT NULL,
    cost REAL
)
""")

# Create visits Table
cur.execute("""
CREATE TABLE IF NOT EXISTS visits(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    visit_date TEXT,
    patient_name TEXT,
    doctor_name TEXT
)
""")

# Create analyses Table
cur.execute("""
CREATE TABLE IF NOT EXISTS analyses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    analysis_name TEXT NOT NULL,
    cost REAL
)
""")

# Create stays Table
cur.execute("""
CREATE TABLE IF NOT EXISTS stays(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    room_number TEXT,
    entry_date TEXT,
    exit_date TEXT
)
""")

# Create patient_analyses Table
cur.execute("""
            
CREATE TABLE IF NOT EXISTS patient_analyses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    analysis_name TEXT,
    doctor_name TEXT,
    analysis_date TEXT
)
""")

con.commit()

#   Main window
mohanned_From = Tk()
mohanned_From.title("نظعامرام مركز طبي - مهند ")
mohanned_From.geometry('800x600')
mohanned_From.configure(background='lightblue')

# Create the Header  
notebook = ttk.Notebook(mohanned_From)
notebook.pack(fill=BOTH, expand=True)



#  Patient Box
patient_tab = Frame(notebook, bg='lightblue') # red
notebook.add(patient_tab, text="المرضى")

patient_frame = LabelFrame(patient_tab, text="إضافة مريض", padx=10, pady=10, bg='lightblue')
patient_frame.pack()

Label(patient_frame, text="اسم المريض:", bg='lightblue').grid(row=0, column=0)
p_name = Entry(patient_frame, width=30)
p_name.grid(row=0, column=1)




#  Doctors box
doctor_tab = Frame(notebook, bg='lightblue')
notebook.add(doctor_tab, text="الأطباء")

doctor_frame = LabelFrame(doctor_tab, text="إضافة طبيب", padx=10, pady=10, bg='lightblue')
doctor_frame.pack()

Label(doctor_frame, text="اسم الطبيب:", bg='lightblue').grid(row=0, column=0)
d_name = Entry(doctor_frame, width=30)
d_name.grid(row=0, column=1)

Label(doctor_frame, text="الوظيفة:", bg='lightblue').grid(row=1, column=0)
d_job = Entry(doctor_frame, width=30)
d_job.grid(row=1, column=1)

Label(doctor_frame, text="التخصص:", bg='lightblue').grid(row=2, column=0)
d_spec = Entry(doctor_frame, width=30)
d_spec.grid(row=2, column=1)




#  Rooms Box
room_tab = Frame(notebook, bg='lightblue')
notebook.add(room_tab, text="الغرف")

room_frame = LabelFrame(room_tab, text="إضافة غرفة", padx=10, pady=10, bg='lightblue')
room_frame.pack()

Label(room_frame, text="رقم الغرفة:", bg='lightblue').grid(row=0, column=0)
r_num = Entry(room_frame, width=30)
r_num.grid(row=0, column=1)

Label(room_frame, text="تكلفة الغرفة:", bg='lightblue').grid(row=1, column=0)
r_cost = Entry(room_frame, width=30)
r_cost.grid(row=1, column=1)




#  Visits Box
visit_tab = Frame(notebook, bg='lightblue')
notebook.add(visit_tab, text="الزيارات")

visit_frame = LabelFrame(visit_tab, text="إضافة زيارة", padx=10, pady=10, bg='lightblue')
visit_frame.pack(pady=10)

Label(visit_frame, text="تاريخ الزيارة:", bg='lightblue').grid(row=0, column=0)
v_date = Entry(visit_frame, width=30)
v_date.grid(row=0, column=1)

Label(visit_frame, text="اسم المريض:", bg='lightblue').grid(row=1, column=0)
v_patient_combo = ttk.Combobox(visit_frame, width=27)
v_patient_combo.grid(row=1, column=1)

Label(visit_frame, text="اسم الطبيب:", bg='lightblue').grid(row=2, column=0)
v_doctor_combo = ttk.Combobox(visit_frame, width=27)
v_doctor_combo.grid(row=2, column=1)




#  analysis Box
analysis_tab = Frame(notebook, bg='lightblue')
notebook.add(analysis_tab, text="التحاليل")

analysis_frame = LabelFrame(analysis_tab, text="إضافة تحليل", padx=10, pady=10, bg='lightblue')
analysis_frame.pack(pady=10)

Label(analysis_frame, text="اسم التحليل:", bg='lightblue').grid(row=0, column=0)
analysis_name = Entry(analysis_frame, width=30)
analysis_name.grid(row=0, column=1)

Label(analysis_frame, text="التكلفة:", bg='lightblue').grid(row=1, column=0)
analysis_cost = Entry(analysis_frame, width=30)
analysis_cost.grid(row=1, column=1)




#  Stays Box
stay_tab = Frame(notebook, bg='lightblue')
notebook.add(stay_tab, text="الإقامة")

stay_frame = LabelFrame(stay_tab, text="إضافة إقامة", padx=10, pady=10, bg='lightblue')
stay_frame.pack(pady=10)

Label(stay_frame, text="اسم المريض:", bg='lightblue').grid(row=0, column=0)
stay_patient_combo = ttk.Combobox(stay_frame, width=27)
stay_patient_combo.grid(row=0, column=1)

Label(stay_frame, text="رقم الغرفة:", bg='lightblue').grid(row=1, column=0)
stay_room_combo = ttk.Combobox(stay_frame, width=27)
stay_room_combo.grid(row=1, column=1)

Label(stay_frame, text="تاريخ الدخول:", bg='lightblue').grid(row=2, column=0)
entry_date = Entry(stay_frame, width=30)
entry_date.grid(row=2, column=1)

Label(stay_frame, text="تاريخ الخروج:", bg='lightblue').grid(row=3, column=0)
exit_date = Entry(stay_frame, width=30)
exit_date.grid(row=3, column=1)





#  Patient analysing Box
patient_analysis_tab = Frame(notebook, bg='lightblue')
notebook.add(patient_analysis_tab, text="تحاليل المرضى")

pa_frame = LabelFrame(patient_analysis_tab, text="إضافة تحليل للمريض", padx=10, pady=10, bg='lightblue')
pa_frame.pack(pady=10)

Label(pa_frame, text="اسم المريض:", bg='lightblue').grid(row=0, column=0)
pa_patient_combo = ttk.Combobox(pa_frame, width=27)
pa_patient_combo.grid(row=0, column=1)

Label(pa_frame, text="اسم التحليل:", bg='lightblue').grid(row=1, column=0)
pa_analysis_combo = ttk.Combobox(pa_frame, width=27)
pa_analysis_combo.grid(row=1, column=1)

Label(pa_frame, text="اسم الطبيب:", bg='lightblue').grid(row=2, column=0)
pa_doctor_combo = ttk.Combobox(pa_frame, width=27)
pa_doctor_combo.grid(row=2, column=1)

Label(pa_frame, text="تاريخ التحليل:", bg='lightblue').grid(row=3, column=0)
pa_date = Entry(pa_frame, width=30)
pa_date.grid(row=3, column=1)




#  Select Box
query_tab = Frame(notebook, bg='lightblue')
notebook.add(query_tab, text="الاستعلامات")
query_frame = LabelFrame(query_tab, text="الاستعلامات", padx=10, pady=10, bg='black')
query_frame.pack(pady=10, fill=BOTH, expand=True)

#  Selecttion
Label(query_frame, text="اختر مريض:", bg='lightblue').grid(row=1, column=0)
query_patient_combo = ttk.Combobox(query_frame, width=20)
query_patient_combo.grid(row=1, column=1, padx=5, pady=10)

Label(query_frame, text="اختر طبيب:", bg='lightblue').grid(row=2, column=0)
query_doctor_combo = ttk.Combobox(query_frame, width=20)
query_doctor_combo.grid(row=2, column=1, padx=5, pady=10)

Label(query_frame, text="اختر غرفة:", bg='lightblue').grid(row=3, column=0)
query_room_combo = ttk.Combobox(query_frame, width=20)
query_room_combo.grid(row=3, column=1, padx=5, pady=10)

#   Show Results in DataGridView
result_text = Text(query_frame, width=100, height=20)
result_text.grid(row=4, column=0, columnspan=4, padx=10, pady=10)




#Adding Functions

# function to add Patient Data 
def add_patient():
    if p_name.get().strip():
        cur.execute("INSERT INTO patients(name) VALUES(?)", (p_name.get().strip(),))
        con.commit()
        messagebox.showinfo("نجاح", "تم إضافة المريض")
        p_name.delete(0, END)
        update_patient_lists() #update the list of
    else:
        messagebox.showerror("خطأ", "يرجى إدخال اسم المريض")


# function to add Doctor Data 
def add_doctor():
    if d_name.get().strip() and d_job.get().strip() and d_spec.get().strip():
        cur.execute("INSERT INTO doctors(name, job, specialty) VALUES(?,?,?)", 
                   (d_name.get().strip(), d_job.get().strip(), d_spec.get().strip()))
        con.commit()
        messagebox.showinfo("نجاح", "تم إضافة الطبيب")
        d_name.delete(0, END)
        d_job.delete(0, END)
        d_spec.delete(0, END)
        update_doctor_lists()
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")


# function to add rooms Data 
def add_room():
    if r_num.get().strip() and r_cost.get().strip():
        try:
            cost_value = float(r_cost.get().strip())
            cur.execute("INSERT INTO rooms(room_number, cost) VALUES(?,?)", 
                       (r_num.get().strip(), cost_value))
            con.commit()
            messagebox.showinfo("نجاح", "تم إضافة الغرفة")
            r_num.delete(0, END)
            r_cost.delete(0, END)
            update_room_lists()
        except ValueError:
            messagebox.showerror("خطأ", "يرجى إدخال تكلفة صحيحة")
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")


# function to add visits Data 
def add_visit():
    if v_date.get().strip() and v_patient_combo.get() and v_doctor_combo.get():
        cur.execute("INSERT INTO visits(visit_date, patient_name, doctor_name) VALUES(?,?,?)", 
                   (v_date.get().strip(), v_patient_combo.get(), v_doctor_combo.get()))
        con.commit()
        messagebox.showinfo("نجاح", "تم إضافة الزيارة")
        v_date.delete(0, END)
        v_patient_combo.set("")
        v_doctor_combo.set("")
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")


# function to add Analysis Data 
def add_analysis():
    if analysis_name.get().strip() and analysis_cost.get().strip():
        try:
            cost_value = float(analysis_cost.get().strip())
            cur.execute("INSERT INTO analyses(analysis_name, cost) VALUES(?,?)", 
                       (analysis_name.get().strip(), cost_value))
            con.commit()
            messagebox.showinfo("نجاح", "تم إضافة التحليل")
            analysis_name.delete(0, END)
            analysis_cost.delete(0, END)
            update_analysis_lists()
        except ValueError:
            messagebox.showerror("خطأ", "يرجى إدخال تكلفة صحيحة")
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")


# function to add Stays Data 
def add_stay():
    if stay_patient_combo.get() and stay_room_combo.get() and entry_date.get().strip() and exit_date.get().strip():
        cur.execute("INSERT INTO stays(patient_name, room_number, entry_date, exit_date) VALUES(?,?,?,?)", 
                   (stay_patient_combo.get(), stay_room_combo.get(), entry_date.get().strip(), exit_date.get().strip()))
        con.commit()
        messagebox.showinfo("نجاح", "تم إضافة الإقامة")
        stay_patient_combo.set("")
        stay_room_combo.set("")
        entry_date.delete(0, END)
        exit_date.delete(0, END)
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")


# function to add Stays Data 
def add_patient_analysis():
    if pa_patient_combo.get() and pa_analysis_combo.get() and pa_doctor_combo.get() and pa_date.get().strip():
        cur.execute("INSERT INTO patient_analyses(patient_name, analysis_name, doctor_name, analysis_date) VALUES(?,?,?,?)", 
                   (pa_patient_combo.get(), pa_analysis_combo.get(), pa_doctor_combo.get(), pa_date.get().strip()))
        con.commit()
        messagebox.showinfo("نجاح", "تم إضافة تحليل المريض")
        pa_patient_combo.set("")
        pa_analysis_combo.set("")
        pa_doctor_combo.set("")
        pa_date.delete(0, END)
    else:
        messagebox.showerror("خطأ", "يرجى إدخال جميع البيانات")





# Functions to Update Data

# Functions to Update Patients list
def update_patient_lists():
    cur.execute("SELECT name FROM patients")
    patients = [row[0] for row in cur.fetchall()]
    v_patient_combo['values'] = patients
    stay_patient_combo['values'] = patients
    pa_patient_combo['values'] = patients
    query_patient_combo['values'] = patients


# Functions to Update doctors list
def update_doctor_lists():
    cur.execute("SELECT name FROM doctors")
    doctors = [row[0] for row in cur.fetchall()]
    v_doctor_combo['values'] = doctors
    pa_doctor_combo['values'] = doctors
    query_doctor_combo['values'] = doctors


# Functions to Update rooms list
def update_room_lists():
    cur.execute("SELECT room_number FROM rooms")
    rooms = [row[0] for row in cur.fetchall()]
    stay_room_combo['values'] = rooms
    query_room_combo['values'] = rooms


# Functions to Update analysis list
def update_analysis_lists():
    cur.execute("SELECT analysis_name FROM analyses")
    analyses = [row[0] for row in cur.fetchall()]
    pa_analysis_combo['values'] = analyses





# Selection Functions


# show patient 
def show_patients():
    result_text.delete(1.0, END)
    cur.execute("SELECT * FROM patients")
    result_text.insert(END, "قائمة المرضى:\n")
    result_text.insert(END, "_" * 30 + "\n")
    for row in cur.fetchall():
        result_text.insert(END, f"الرقم: {row[0]}, الاسم: {row[1]}\n")


# show doctors 
def show_doctors():
    result_text.delete(1.0, END)
    cur.execute("SELECT * FROM doctors")
    result_text.insert(END, "قائمة الأطباء:\n")
    result_text.insert(END, "_" * 30 + "\n")
    for row in cur.fetchall():
        result_text.insert(END, f"الرقم: {row[0]}, الاسم: {row[1]}, الوظيفة: {row[2]}, التخصص: {row[3]}\n")


# show rooms 
def show_rooms():
    result_text.delete(1.0, END)
    cur.execute("SELECT * FROM rooms")
    result_text.insert(END, "قائمة الغرف:\n")
    result_text.insert(END, "" * 30 + "\n")
    for row in cur.fetchall():
        result_text.insert(END, "الرقم: {row[0]}, رقم الغرفة: {row[1]}, التكلفة: {row[2]}\n")


# show visits 
def show_visits():
    result_text.delete(1.0, END)
    cur.execute("SELECT * FROM visits")
    result_text.insert(END, "قائمة الزيارات:\n")
    result_text.insert(END, "_" * 30 + "\n")
    for row in cur.fetchall():
        result_text.insert(END, f"الرقم: {row[0]}, التاريخ: {row[1]}, المريض: {row[2]}, الطبيب: {row[3]}\n")


# show patient visits 
def show_patient_visits():
    if query_patient_combo.get():
        result_text.delete(1.0, END)
        cur.execute("SELECT * FROM visits WHERE patient_name=?", (query_patient_combo.get(),))
        result_text.insert(END, f"زيارات المريض {query_patient_combo.get()}:\n")
        result_text.insert(END, "_" * 30 + "\n")
        for row in cur.fetchall():
            result_text.insert(END, f"التاريخ: {row[1]}, الطبيب: {row[3]}\n")


# show doctor visits 
def show_doctor_visits():
    if query_doctor_combo.get():
        result_text.delete(1.0, END)
        cur.execute("SELECT * FROM visits WHERE doctor_name=?", (query_doctor_combo.get(),))
        result_text.insert(END, f"زيارات الطبيب {query_doctor_combo.get()}:\n")
        result_text.insert(END, "_" * 30 + "\n")
        for row in cur.fetchall():
            result_text.insert(END, f"التاريخ: {row[1]}, المريض: {row[2]}\n")


# show all patients anlysis
def show_all_patient_analyses():
    result_text.delete(1.0, END)
    cur.execute("""
        SELECT pa.patient_name, pa.analysis_name, a.cost, pa.doctor_name, pa.analysis_date 
        FROM patient_analyses pa 
        JOIN analyses a ON pa.analysis_name = a.analysis_name
        ORDER BY pa.patient_name
    """)
    result_text.insert(END, "جميع تحاليل المرضى:\n")
    result_text.insert(END, "_" * 80 + "\n")
    for row in cur.fetchall():
        result_text.insert(END, f"المريض: {row[0]}, التحليل: {row[1]}, التكلفة: {row[2]} ريال, الطبيب: {row[3]}, التاريخ: {row[4]}\n")


# show all stays data 
def show_all_stays():
    result_text.delete(1.0, END)
    cur.execute("SELECT * FROM stays")
    result_text.insert(END, "جميع الإقامات:\n")
    result_text.insert(END, "_" * 80 + "\n")
    
    for row in cur.fetchall():
        result_text.insert(END, f"الرقم: {row[0]}, المريض: {row[1]}, الغرفة: {row[2]}, دخل: {row[3]}, خرج: {row[4]}\n")


# show cost that is over 500
def show_expensive_analyses():
    result_text.delete(1.0, END)
    cur.execute("""
        SELECT analysis_name, cost 
        FROM analyses 
        WHERE cost > 500 
        ORDER BY cost DESC
    """)
    
    result_text.insert(END, "التحاليل التي تجاوزت التكلفة 500 ريال:\n")
    result_text.insert(END, "_" * 50 + "\n")
    
    for row in cur.fetchall():
        result_text.insert(END, f"اسم التحليل: {row[0]}, التكلفة: {row[1]} ريال\n")






#______________________________________________#
# عرض تحاليل مريض محدد مع التكلفة
def show_patient_analyses_with_cost():
    if query_patient_combo.get():
        result_text.delete(1.0, END)
        cur.execute("""
            SELECT pa.analysis_name, a.cost, pa.doctor_name, pa.analysis_date 
            FROM patient_analyses pa 
            JOIN analyses a ON pa.analysis_name = a.analysis_name
            WHERE pa.patient_name = ?
            ORDER BY pa.analysis_date
        """, (query_patient_combo.get(),))
        
        result_text.insert(END, f"تحاليل المريض {query_patient_combo.get()} مع التكلفة:\n")
        result_text.insert(END, "_" * 80 + "\n")
        
        total_cost = 0
        for row in cur.fetchall():
            result_text.insert(END, f"التحليل: {row[0]}, التكلفة: {row[1]} ريال, الطبيب: {row[2]}, التاريخ: {row[3]}\n")
            total_cost += row[1]
        
        result_text.insert(END, "_" * 80 + "\n")
        result_text.insert(END, f"إجمالي التكلفة: {total_cost} ريال\n")


# عرض المرضى الذين تجاوزت إقامتهم أسبوع
def show_patients_long_stay():
    result_text.delete(1.0, END)
    
    # أولاً نحصل على جميع البيانات
    cur.execute("SELECT patient_name, room_number, entry_date, exit_date FROM stays")
    stays = cur.fetchall()
    
    result_text.insert(END, "المرضى الذين تجاوزت إقامتهم أسبوع:\n")
    result_text.insert(END, "_" * 80 + "\n")
    
    long_stay_patients = []
    
    for row in stays:
        patient_name = row[0]
        room_number = row[1]
        entry_date = row[2]
        exit_date = row[3]
        
        try:
            # حساب الأيام باستخدام julianday
            if exit_date and exit_date.strip():
                # المريض خرج
                cur.execute("SELECT julianday(?) - julianday(?)", (exit_date, entry_date))
                days_result = cur.fetchone()
                stay_days = days_result[0] if days_result[0] else 0
                exit_status = f"خرج في: {exit_date}"
            else:
                # المريض لا يزال في المستشفى
                cur.execute("SELECT julianday('now') - julianday(?)", (entry_date,))
                days_result = cur.fetchone()
                stay_days = days_result[0] if days_result[0] else 0
                exit_status = "لا يزال في المستشفى"
            
            # إذا كانت الإقامة أكثر من 7 أيام
            if stay_days > 7:
                long_stay_patients.append((patient_name, room_number, entry_date, exit_status, int(stay_days)))
                
        except Exception as e:
            # في حالة وجود خطأ في التاريخ، نعرض البيانات كما هي
            result_text.insert(END, f"خطأ في حساب تاريخ المريض: {patient_name} - {str(e)}\n")
    
    # ترتيب النتائج حسب مدة الإقامة (الأطول أولاً)
    long_stay_patients.sort(key=lambda x: x[4], reverse=True)
    
    if long_stay_patients:
        for patient_data in long_stay_patients:
            result_text.insert(END, f"المريض: {patient_data[0]}, الغرفة: {patient_data[1]}, دخل في: {patient_data[2]}, {patient_data[3]}, مدة الإقامة: {patient_data[4]} يوم\n")
    else:
        result_text.insert(END, "لا توجد إقامات تجاوزت الأسبوع\n")
        
    result_text.insert(END, f"\nإجمالي المرضى: {len(long_stay_patients)} مريض\n")
#______________________________________________#







# Adding buttons 
Button(patient_frame, text="إضافة المريض", command=add_patient, bg='lightgreen').grid(row=1, column=0, columnspan=2, pady=10)

Button(doctor_frame, text="إضافة الطبيب", command=add_doctor, bg='lightgreen').grid(row=3, column=0, columnspan=2, pady=10)

Button(room_frame, text="إضافة الغرفة", command=add_room, bg='lightgreen').grid(row=2, column=0, columnspan=2, pady=10)

Button(visit_frame, text="إضافة الزيارة", command=add_visit, bg='lightgreen').grid(row=3, column=0, columnspan=2, pady=10)

Button(analysis_frame, text="إضافة التحليل", command=add_analysis, bg='lightgreen').grid(row=2, column=0, columnspan=2, pady=10)

Button(stay_frame, text="إضافة الإقامة", command=add_stay, bg='lightgreen').grid(row=4, column=0, columnspan=2, pady=10)

Button(pa_frame, text="إضافة التحليل", command=add_patient_analysis, bg='lightgreen').grid(row=4, column=0, columnspan=2, pady=10)



#  selection buttons
Button(query_frame, text="عرض جميع المرضى", command=show_patients, bg='lightcoral').grid(row=0, column=0, padx=5, pady=5)

Button(query_frame, text="عرض جميع الأطباء", command=show_doctors, bg='lightcoral').grid(row=0, column=1, padx=5, pady=5)

Button(query_frame, text="عرض جميع الغرف", command=show_rooms, bg='lightcoral').grid(row=0, column=2, padx=5, pady=5)

Button(query_frame, text="عرض جميع الزيارات", command=show_visits, bg='lightcoral').grid(row=0, column=3, padx=5, pady=5)

Button(query_frame, text="زيارات المريض", command=show_patient_visits, bg='lightyellow').grid(row=1, column=2, padx=5, pady=10)

Button(query_frame, text="زيارات الطبيب", command=show_doctor_visits, bg='lightyellow').grid(row=2, column=2, padx=5, pady=10)

Button(query_frame, text="جميع تحاليل المرضى", command=show_all_patient_analyses, bg='lightgreen').grid(row=3, column=0, padx=5, pady=10)

Button(query_frame, text="تحاليل المريض مع التكلفة", command=show_patient_analyses_with_cost, bg='lightgreen').grid(row=3, column=1, padx=10, pady=10)

Button(query_frame, text="عرض جميع الإقامات", command=show_all_stays, bg='lightblue').grid(row=2, column=3, padx=5, pady=10)




#________________________________#
Button(query_frame, text="المرضى إقامة أكثر من أسبوع", command=show_patients_long_stay, bg='orange').grid(row=3, column=2, padx=5, pady=10)
Button(query_frame, text="التحاليل أكثر من 500 ريال", command=show_expensive_analyses, bg='orange').grid(row=3, column=3, padx=5, pady=10)
#________________________________#



# updating lists when we start
update_patient_lists()
update_doctor_lists()
update_room_lists()
update_analysis_lists()

mohanned_From.mainloop()
