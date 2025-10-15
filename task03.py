import re

def normalize_phone(phone_number):
    # remove all chars except numbers and +
    cleaned_number = re.sub(r'[^\d+]', '', phone_number)
    # check if + symbol exists
    if cleaned_number.startswith('+'):
        return cleaned_number
    # check if code of the country is present
    if cleaned_number.startswith('380'):
        return '+' + cleaned_number
    
    return '+38' + cleaned_number

try:
    raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Normalized phone numbers are:", sanitized_numbers)
except:
    print("Unexpected error happened")


    
