#=================================================
# MY DAILY MOOD ADVISOR
#=================================================

name = input("Enter your name: ")
mood = input("How are you feeling today? happy/sad/tired/stressed/excited: ")
energy = int(input("Enter you energy level from 1 to 10: "))

if energy < 3:
     print("Alert: Your energy seems low today: LOW CORTISOL ALERT ")

if energy >= 5:
     print("SONION, Take a chill pill if going to energetic")
else:
     print("Go slow and ez")

if mood == "happy":
 advice = "Happy happy ha - ppy"
elif mood == "sad":
    advice = "EMO ERA"
elif mood == "tired":
    advice = "TIme to restock de candies 101"
elif mood == "excited":
    advice = "too bad, test is tommorrow"
else:
    advice = "Chill man"


import datetime
today = datetime.datetime.now()

print("\n==============================================================")
print("Daily Mood Adivsor Report (D.M.A.R)")
print("================================================================")
print("Name: ", name)
print("Mood: ", mood)
print("Energy Level:", energy)
print("Date and Time: ", today)
print("Advice: ",advice)
print("=================================================================")

