# import time
# printing numbers from 1 to 10 using a for loop
# print("T minus:")
# for i in range(10, 0, -1):
#     time.sleep(1)  # Pause for 1 second
#     print("This is loop iteration number:", i)

# print("Liftoff! ")

# for loop for table of a number
# number = int(input("which times table?: "))

# for i in range(1, 11):
#     result = number * i
#     print(f"{number} x {i} = {result}")    

# password = "python"

# while True:
#     user_input = input("Enter the password: ")
#     if user_input == password:
#         print("Access granted!")
#         break
#     else:
#         print("Incorrect password. Please try again.")



while True: 
    mood = input("How are you feeling today? (happy/sad/neutral): ")
    if mood.lower() == "happy":
        print("That's awesome! Keep up the good work!")
        break
    elif mood.lower() == "sad":
        print("I'm sorry to hear that. Try to find something that makes you feel better.")
        break
    elif mood.lower() == "neutral":
        print("I see. Take care of yourself today.")
        break
    else:
        print("Invalid input. Please enter 'happy', 'sad', or 'neutral'.")
        