print("Welcome to the Magical Forest Adventure Mad Libs! 🌲🦄")
print("Let's make a magical story together!\n")

adjective1 = input("Enter an adjective: ")
adjective2 = input("Enter another adjective: ")
creature = input("Name a creature (like dragon, unicorn, or fairy): ").lower()
place = input("Enter a place (like forest, castle, or cave): ")
verb = input("Enter a verb (like fly, run, or dance): ").lower()
emotion = input("Enter an emotion (like happy, scared, or amazed): ").lower()
item = input("Name a magical object (like wand, sword, or crystal): ")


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