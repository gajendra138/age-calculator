from datetime import date, datetime

dob_str = input("Enter DOB (DD-MM-YYYY): ")

dob = datetime.strptime(dob_str, "%d-%m-%Y").date()
today = date.today()

years = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    years -= 1

print(f"Age: {years} years")
