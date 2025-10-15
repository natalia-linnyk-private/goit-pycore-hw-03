from datetime import datetime

def get_days_from_today(date):
    try:
        input_date = datetime.strptime(date, '%Y-%m-%d').date() # parse str into date
        todays_date = datetime.today().date() # get todays date
        difference = input_date - todays_date # calculate difference between dates
        return str(difference.days)
    except ValueError:
        return "Wrong date format"

date_str = input("Select date in format 'YYYY-MM-DD': ")
result = get_days_from_today(date_str)
if result.isdigit():
    print(f"Difference in dates is : {result} days")
else:
    print(result)

