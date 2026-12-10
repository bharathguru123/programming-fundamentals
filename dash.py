# Name: Kannadiga Coder
first_name = str(input("Please enter your first name: "))
last_name = str(input("Please enter your last name: "))
name = first_name + " " + last_name

# Wellbeing and Goals
mood = str(input("How are you feeling today? happy/sad/neutral: "))
if mood.lower() == "happy":
    print("That's awesome! Keep up the good work!")
elif mood.lower() == "sad":
    print("I'm sorry to hear that. Try to find something that makes you feel better.")
else:
    print("I see. Take care of yourself today.")

old_energy_level = float(input("On a scale of 0 to 100, how would you rate your current energy level? 0-100: "))
if old_energy_level > 50:
    print("Great! You have a good amount of energy today. Keep up the positive vibes!")
elif old_energy_level < 50:
    print("It seems like your energy level is a bit low. Consider taking a short break or doing something relaxing to recharge.")
elif old_energy_level == 50:
    print("Your energy level is right in the middle. Take care of yourself and try to stay balanced.")
else:
    print("Please enter a valid energy level between 0 and 100.")

rest = float(input("How much rest did you get last night (in hours)? "))
new_energy_level = old_energy_level + (rest * 5)  # Assuming each hour of rest increases energy by 5%

Goals = str(input("What is your current goal? read/exercise/learn: "))
if Goals.lower() == "exercise":
    print("That's a great goal! Remember to stay consistent and enjoy the process.")
elif Goals.lower() == "learn":
    print("That's a fantastic goal! Keep up the great work.")
else:
    print("That's a good goal! Stay focused and motivated.")    

if mood.lower() == "happy" and new_energy_level > 50 and Goals.lower() == "exercise":
    print("You're in a great state of mind and energy! Keep up the good work with your exercise routine!")
elif mood.lower() == "sad" or new_energy_level < 50 or Goals.lower() == "learn":
    print("It seems like you're feeling down and low on energy. Remember to take breaks and focus on your learning goals.")



print("===============================")
print("Welcome to the Dash Application!")
print("===============================")
print()
print("Welcome back, " + name + "! Let's explore the world of Dash together.")
print()
print("WELLBEING")
print("Mood: " + mood)
print("Energy Level: " + str(new_energy_level) + "%")
print()
print("GOALS")
print("Current Goal: " + Goals)
