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
    creature_action = "The dragon breathed bright " + adjective2 + " fire that sparkled in the air!"
elif creature == "unicorn":
    creature_action = "The unicorn used its glowing horn to " + verb + " across the " + place + "."
elif creature == "fairy":
    creature_action = "The fairy fluttered around, spreading " + adjective2 + " dust everywhere!"
else:
    creature_action = "The " + creature + " decided to " + verb + " around the " + place + ", spreading magic!"


story = "One " + adjective1 + " morning, I walked into a " + place + ".\n"
story += "Suddenly, I saw a " + creature + " holding a shiny " + item + ".\n"
story += creature_action + "\n"
story += "I felt so " + emotion + " after seeing that magical sight.\n"
story += "It was the most " + adjective2 + " day ever!"

print("\n--- Your Magical Story ---")
print(story)
print("\nThanks for playing! 🌟")