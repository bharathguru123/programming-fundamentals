mood = input("How are you feeling today? (happy/sad/neutral)")
if mood.lower() == "happy":
    print("That's awesome! Keep up the good work!")
elif mood.lower() == "sad":
    print("I'm sorry to hear that. Try to find something that makes you feel better.")
else:
    print("I see. Take care of yourself today.")

energy = int(input("Enter your energy level (0-100): "))

if energy > 50:
    print("Great! You have a good amount of energy today. Keep up the positive vibes!")
elif energy < 50:
    print("It seems like your energy level is a bit low. Consider taking a short break or doing something relaxing to recharge.")
elif energy == 50:
    print("Your energy level is right in the middle. Take care of yourself and try to stay balanced.")
elif energy < 0 or energy > 100:
    print("Please enter a valid energy level between 0 and 100.")
else:
    print("It seems like your energy level is a bit low. Consider taking a short break or doing something relaxing to recharge.")
