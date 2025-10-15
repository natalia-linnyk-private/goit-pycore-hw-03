import random

def get_numbers_ticket(min, max, quantity):
    result = []
    
    if min < 1 or max > 1000 or min > max:
        return result
    # if it's not possible to genarate selected amount of unique numbers
    # otherwise we will have an eternal cycle
    if max_value - min_value < quantity_value:
        return result
    
    while len(result) < quantity:
        rand_number = random.randint(min, max);
        if rand_number not in result:
            result.append(rand_number)
    result.sort()
    return result

try:
    min_value = int(input("Select min value of range: "))
    max_value = int(input("Select max value of range: "))
    quantity_value = int(input("Select quantity of numbers from range: "))

    result = get_numbers_ticket(min_value, max_value, quantity_value)
    print(f"Your lottery numbers: {result}")
except ValueError:
    print("Value should be a number")
