import datetime

def validate_date(year, month, day):
    """يتأكد من صحة التاريخ"""
    try:
        return datetime.date(year, month, day)
    except:
        return None

def calculate_age(birthdate):
    """حساب العمر"""
    today = datetime.date.today()
    age = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1
    return age

def get_day_name(date_obj):
    """إرجاع اسم اليوم"""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[date_obj.weekday()]

people = []

print("Enter people data. Type 'stop' to finish.\n")

while True:
    name = input("Enter name: ")
    if name.lower() == "stop":
        break

    try:
        year = int(input("Enter birth year: "))
        month = int(input("Enter birth month: "))
        day = int(input("Enter birth day: "))
    except:
        print(f"Invalid date ({name}) — non‑numeric value.")
        continue

    birthdate = validate_date(year, month, day)
    if not birthdate:
        print(f"Invalid date ({name})")
        continue

    age = calculate_age(birthdate)
    day_name = get_day_name(birthdate)

    people.append({
        "name": name,
        "birthdate": birthdate,
        "age": age,
        "day": day_name
    })

print("\n==============================")
print("RESULTS")
print("==============================")

# عدد الأشخاص
print(f"Total people: {len(people)}")

# حالة شخص واحد فقط
if len(people) <= 1:
    print("There is no oldest or youngest person.")
else:
    # الأكبر والأصغر
    oldest = max(people, key=lambda p: p["age"])
    youngest = min(people, key=lambda p: p["age"])

    print(f"Oldest person: {oldest['name']} ({oldest['age']} years)")
    print(f"Youngest person: {youngest['name']} ({youngest['age']} years)")

# ترتيب من الأكبر للأصغر
print("\nSorted from oldest to youngest:")
sorted_people = sorted(people, key=lambda p: p["age"], reverse=True)
for p in sorted_people:
    print(f"{p['name']} — {p['age']} years")

# الطباعة بالعكس
print("\nReversed input order:")
for p in reversed(people):
    print(p["name"])

# مواليد يوم الأحد
print("\nPeople born on Sunday:")
sunday_people = [p["name"] for p in people if p["day"] == "Sunday"]

if sunday_people:
    for name in sunday_people:
        print(name)
else:
    print("No one was born on Sunday.")
