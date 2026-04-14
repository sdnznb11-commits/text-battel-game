from character import Hero, Villain
from checking import is_num , check_choice
from ui import menu, between_things, after_turns , after_events
from story import beginning , bad_ending , good_ending , transformation_scene

hero1 = Hero (None , 100)
villain1 = Villain("villain", 100)

def GamePlay ():
    global hero1, villain1
    after_events()
    name = input("enter the character name: ")
    while hero1.set_name(name) == 0:
        name = input("enter the character name: ")
    
    after_events()
    hero1 = Hero (name , 100)
    beginning (name)

    #the battel continue until one of th characters dies
    while villain1.is_alive() and hero1.is_alive():
        #hero turns
        after_turns()
        print(menu)
        attack_choice = input("--> ")
        while is_num(attack_choice) == 0 or check_choice(attack_choice) == 0:
            attack_choice = input("--> ")
        
        attack_choice = int(attack_choice)
        if attack_choice == 1:
            print(name, " has used the Normal attack!")
            hero1.NormalAttack(villain1)
            print(between_things())
        elif attack_choice == 2:
            print (name, " has used the Special Attack")
            hero1.SpecialAttack(villain1)
            print(between_things())
        else:
            print (name, " has used the Special Attack")
            hero1.PowerAttack(villain1)
            print(between_things())

        if villain1.get_health() <= 30 and not villain1.transform():
            transformation_scene()
            villain1.transform()
        
        print(between_things())
        print(villain1.health("Villain"))
        print(after_turns())

        #villain turn
        villain_attack = villain1.get_attack()
        if villain_attack == 1:
            print ("Villain has used the Normal Attack!")
            villain1.NormalAttack(hero1)
            print(between_things())
        elif villain_attack == 2:
            print ("Villain has used the Special attack!")
            villain1.SpecialAttack(hero1)
            print(between_things())
        else:
            print ("Villain has used the Power attack!")
            villain1.PowerAttack(hero1)
            print(between_things())
        
        print(between_things())
        print(hero1.health(name))

    after_events()
    if hero1.is_alive():
        good_ending(name)
    else:
        bad_ending(name)
    
    after_events()


def achievement():
    pass