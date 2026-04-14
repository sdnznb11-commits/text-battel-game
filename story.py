from ui import waiting , after_events , after_turns , between_things, speech

def beginning (name):
    after_events()
    print (f"{name} walks through the castle halls.\n")
    waiting (3)
    print(f"It is dark… suffocating… almost alive.\n")
    waiting (3)
    print(f"Nothing is stopping him now. \nHe is on a mission.\n")
    waiting (5)
    print (f"He enters a vast, empty room… \nand stops in front of a towering throne.\n")
    waiting (7)
    print (f"The Villain sits there, unmoved.\n")
    waiting (3)
    print(f"He looks at {name} with clear annoyance.\n")
    waiting (5)
    print(speech ("Villain", "So… you actually came here to kill me?"))
    waiting (5)
    print("\nA smirk slowly forms on his face.\n")
    waiting (3)
    print(speech ("Villain" , " I can't believe a child like you has the nerve to stand in front of me like that."))
    waiting (8)
    print('\n')
    print(speech (name , "Stop playing around and fight me!! \nI'm going to kill you and end all the destruction you brought to this world!"))
    waiting (8)
    print("\n")
    print(speech ("Villain" , "Heh… fine. I won’t refuse a fight."))
    waiting (5)
    print ("\nThe Villain grabs his sword…\nand steps down from the throne, walking toward Hero.")
    waiting (8)
    after_events()

def transformation_scene():
    after_events()
    print(speech ("Villain", "You're stronger than I expected..."))
    waiting (5)
    print("\nHis expression shifts — no more arrogance, just intensity.\n")
    waiting (7)
    print(speech ("Villain", "I won’t hold back anymore."))
    waiting (4)
    print ("\nA violent surge of energy erupts around him. \n")
    waiting (5)
    print("\nThe Villain begins to transform…\n")
    waiting (3)
    print("\nHis presence grows heavier… overwhelming.\n")
    waiting (5)
    print("\nHe looks stronger now. Much stronger.\n")
    waiting (4)
    print("\nEven his wounds begin to fade… his strength restored.")
    waiting (5)
    after_events()

def good_ending(name):
    after_events()
    print(f"{name} stands over the fallen Villain.\n")
    waiting (5)

    print("The man coughs blood, barely able to breathe…")
    waiting (5)
    print("his body collapsing against the cold ground.\n")
    waiting (5)

    print(f"{name}’s eyes are cold. Empty.")
    waiting (3)
    print("No hesitation. No mercy.\n")
    waiting (3)

    print("The Villain slowly looks up… noticing that look.\n")
    waiting (5)

    print("A faint scoff escapes him.\n")
    waiting (3)

    print(speech("Villain", "If anyone saw your face right now…\nthey’d never believe you’re the hero.\n"))
    waiting (7)

    print(speech(name, "I never said I was.\n"))
    waiting (3)

    print(f"{name} picks up the Villain’s sword…")
    waiting (3)
    print("and points it down at him.\n")
    waiting (3)

    print(speech( name ,"I’m just someone who's ment to fix the world.\n"))
    waiting (7)

    print("A sudden movement—\n")
    waiting (3)

    print("A sharp sound.\n")
    waiting (3)

    print("Silence.\n")
    waiting (8)
    after_events()

def bad_ending(name):
    after_events()
    print("The Villain stands over Hero’s broken body.\n")
    waiting (5)

    print("Blood spreads beneath him as he struggles to breathe.\n")
    waiting (5)

    print(speech("Villain" , "Already dying?\n"))
    waiting (3)

    print("A cruel smile appears.\n")
    waiting (3)

    print(speech("Villain", "What a disappointment.\n"))
    waiting (4)

    print(speech(name , "SHUT UP!!"))
    waiting (3)
    print("I'm only losing because you're stronger than me!\n")
    waiting (5)

    print(speech(name , "In this world…"))
    waiting (3)
    print("there will always be someone stronger.\n")
    waiting (5)

    print(speech(name, "One day…"))
    waiting (3)
    print("someone far stronger than you will appear.")
    waiting (5)
    print("And they will end you.\n")
    waiting (3)

    print("The Villain laughs quietly.\n")
    waiting (4)

    print(speech("Villain" , "Not only do you look like a child…"))
    waiting (5)
    print("you think like one too.\n")
    waiting (3)

    print("He smirks.\n")
    waiting (3)

    print(speech("Villain" , "Do you want to know why I’m strong?\n"))
    waiting (5)

    print("Hero says nothing…")
    waiting (4)
    print("just watches, barely conscious.\n")
    waiting (5)

    print("Blood keeps flowing.")
    waiting (3)
    print("He knows he won’t last much longer.\n")
    waiting (5)

    print(speech("Villain" , "In this world, many people dream…"))
    waiting (4)

    print("But most of them never achieve anything.\n")
    waiting (7)

    print(speech("Villain" , "Only the one who breaks the cycle…"))
    waiting (5)
    print("can turn their dream into reality.\n")
    waiting (5)

    print(speech("Villain" , "That’s why I’m strong.\n"))
    waiting (5)

    print("A pause.\n")
    waiting (3)

    speech("Villain" , "Do you understand?\n")
    waiting (5)

    print("...\n")
    waiting (5)

    print("No answer.\n")
    waiting (3)

    print("The Villain looks closer.\n")
    waiting (5)

    print("The smile fades from his face.\n")
    waiting (5)

    print("Hero is already dead.\n")
    waiting (8)
    after_events()
