from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    result = []
    todays_date = datetime.today().date()
    for user in users:
        try:
            birthday_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
            next_birthday_date = datetime(year=todays_date.year, month=birthday_date.month, day=birthday_date.day).date()
        
            if next_birthday_date < todays_date:
                next_birthday_date = datetime(year=todays_date.year + 1, month=birthday_date.month, day=birthday_date.day).date()
        
            birthday_weekday = next_birthday_date.weekday() #day of week
            # date transfer depending on the day of the week
            if birthday_weekday >= 5:
                days_until_monday = 7 - birthday_weekday
                congratulation_date = next_birthday_date + timedelta(days=days_until_monday)
            else:
                congratulation_date = next_birthday_date
        
            # difference between todays date and congrats date
            difference = congratulation_date - todays_date
            if difference.days <= 7:
                user_congrats = {"name": user["name"], "congratulation_date": congratulation_date.strftime("%Y.%m.%d")}
                result.append(user_congrats)
        except ValueError:
            user_name = user["name"]
            print(f"Wrong date format for user with name = {user_name}")
    return result

users = [
    {"name": "John Doe", "birthday": "1985.10.18"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Jhone Smith", "birthday": "1991.10.15"},
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Congrats date list for this week: ", upcoming_birthdays)