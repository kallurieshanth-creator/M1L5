print ("SmartSchoolDayPlanner")
day = input("Enter the day of the week (Monday to Sunday): ")
weather = input("Enter the weather (Sunny, Rainy, Cloudy):")
homework = input("Is your homework done? (Yes/No):") 
print(f"=== Your plan for {day} ===")
# Step 4 :
if day == "Saturday" or day == "Sunday":
    print("weekend")
elif day == "Monday":    
    print("first day of the week")
elif day == "Friday":
    print("entering weekend")
else:
    print("other school days")
# Step 5 :
if weather == "Sunny" and homework == "Yes":
    print("It's sunny and your homework is done go to the park")
# Step 6 : 
if weather == "Rainy" or weather == "Cloudy":
    print("The weather is rainy or cloudy today")
# Step 7 :
if not (homework == "Yes"):
    print("Your homework is not done yet")
if (day == "Saturday" or day == "Sunday") and weather == "Sunny" and not (homework == "No"):
    print("Best plan:Enjoy a sunny weekend day since your homework is taken care of.")
elif (day == "Monday" or day == "Friday") and (weather == "Rainy" or weather == "Cloudy") and not (homework == "Yes"):
    print("Best plan: Stay in, finish your homework, and keep it cozy.")
elif not (day == "Saturday" or day == "Sunday") and weather == "Sunny" and not (homework == "Yes"):
    print("Best plan: Finish your schoolwork quickly so you can enjoy the sunny day.")
else:
    print("Best plan: Follow your routine and tackle tasks one step at a time.")
# Step 9: 
print("Plan Complete Have a Wonderful Day")