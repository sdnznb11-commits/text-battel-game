import time


line = "\n"
menu = line*5 + "choose your next move:\n 1)Normal Attack \n2)Special Attack \n 3)Power Attack"
decuration = "="*20

main_menu = decuration + "\n Battel Game \n" + decuration + "\n \n1)start new game \n2)show achievement \n3)exit"


def speech(talker, words):
    return f"{talker}: {words}"

def for_title(title):
    return f"{decuration}{title}{decuration}"

def string_error():
    return "invalid Input! this statment can't be a number."

def number_error():
    return "Invalid Input!this statment can't be string\nplease enter a number."

def invalid_choice():
    return "please enter a valid choice number."

def waiting(seconds):
    time.sleep(seconds)


#I'll try to make some basic features that will never change through the game

def after_events():
    return line * 10

def after_turns():
    return line*6

def between_things():
    return line * 2