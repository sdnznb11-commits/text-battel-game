from ui import number_error , invalid_choice , string_error

def is_num(number):
    number = str(number)
    try:
        number = int(number)
        return number
    except ValueError:
        print (number_error())
        return 0

def check_choice(choice):
    choice = int(choice)
    if choice > 3 or choice < 1:
        print (invalid_choice())
        return 0
    else:
        return choice

def check_name(name):
    if name.isdecimal():
        print (string_error())
        return 0
    else:
        return name
