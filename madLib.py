print("Welcome to the Magical Forest Adventure Mad Libs! 🌲🦄")
print("Let's create your own enchanted story!")

adjective1 = input("Enter an adjective: ")
adjective2 = input("Enter another adjective: ")
creature = input("Name a mythical creature (e.g., dragon, unicorn, fairy): ").lower()
place = input("Enter a magical place (e.g., castle, cave, meadow): ")
verb = input("Enter a verb (e.g., fly, dance, explore): ").lower()
emotion = input("Enter an emotion (e.g., amazed, frightened, joyful): ").lower()
item = input("Name a magical object (e.g., wand, sword, crystal): ").lower()

if creature == "dragon":
    creature_action = f"The {creature} breathed {adjective2} fire that lit up the entire {place}!"
elif creature == "unicorn":
    creature_action = f"The {creature} used its glowing horn to {verb} across the sky, leaving a trail of rainbows."
elif creature == "fairy":
    creature_action = f"The {creature} fluttered around, sprinkling {adjective2} dust everywhere."
else:
    creature_action = f"The mysterious {creature} decided to {verb} through the {place}, spreading magic along the way."
