#08.04.26
from ui import main_menu , after_events
from checking import check_choice, is_num
from game import GamePlay

print(main_menu)
user_choice = input("--> ")

while is_num(user_choice) == 0:
    user_choice = input("--> ")

#keep playing until user choose to exit
while user_choice != "3":
    #keep demending for choice until its valid
    while check_choice(user_choice) == 0:
        user_choice = input("--> ")
        while is_num(user_choice) == 0:
            user_choice = input("--> ")
    
    user_choice = int(user_choice)
    if user_choice == 1:
        GamePlay()
        print("Thanks for playing ^V^\n \n")
    elif user_choice == 2:
        print(after_events())
        print("uchivements will be added soon!")

    print ("\n\n\n")
    print(main_menu)
    user_choice = input("--> ")

    while is_num(user_choice) == 0:
        user_choice = input("--> ")

print (after_events())
print("Thanks for playing \n <3")