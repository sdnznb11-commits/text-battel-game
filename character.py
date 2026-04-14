from checking import check_name
from random import randint

class Character:
    
    def __init__(self, name, health):
        self.__name = name
        self.__health = health

    #getter methods
    def get_name(self):
        return self.__name
    
    def get_health(self):
        return self.__health
    
    #setter methods
    def set_name(self, value):
        if check_name(value) == 0:
            print("please enter a valid character name.")
            return 0
        else:
            self.__name = value


    #damage
    def take_damage(self, damage):
        self.__health -= damage
    
    #attacks
    def NormalAttack(self, target):
        damage = 10
        target.take_damage(damage)
    
    def SpecialAttack (self, target):
        possibility = randint (0,2)
        if possibility > 0:
            damage = 30
        else:
            print("the attack was missed!")
            damage = 0
        
        target.take_damage(damage)
    
    def PowerAttack (self, target):
        possibility = randint (0,1)
        if possibility == 1:
            damage = 50
        else:
            print("the attack was missed!")
            damage = 0
        
        target.take_damage(damage)
    
    #checking if the character is alive
    def is_alive(self):
        if self.__health > 0:
            return True
        else:
            return False
    
    def health(self, name):
        return f"{name}'s current health is {self.__health}"

class Villain (Character):
    def transform (self):
        self._Character__health += 50
        return True
    
    def get_attack(self):
        attack = randint(1,3)
        return attack
    
class Hero (Character):
    #gonna add a healing system
    pass

