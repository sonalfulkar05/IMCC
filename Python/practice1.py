# store admission dates of students using datetime module
from datetime import datetime   

admission_dates = [
    datetime(2023, 9, 1),
    datetime(2023, 9, 15),
    datetime(2023, 10, 1)
]
#display admission dates
for date in admission_dates:
    print(date.strftime("%Y-%m-%d"))
    
#take the input from user
user_input = input("Enter an admission date (YYYY-MM-DD): ")
user_date = datetime.strptime(user_input, "%Y-%m-%d")
print(user_date.strftime("%Y-%m-%d"))
