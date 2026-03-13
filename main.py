minutes = input("Enter the total number of minutes: ")
hours = int(minutes) // 60
minutesresult = int(minutes) % 60
print(f"{minutes} minutes is {hours} hours and {minutesresult} minutes")
