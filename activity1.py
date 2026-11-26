# Smart School Day Planner
print("=== Smart School Day Planner ===")
print("Answer These 3 Question And I Will Plan Your Day!\n")

day      = input("What Day Is It? (Monday to Sunday): ").strip().capitalize()
weather  = input("How Is The Weather? ( Sunny / Rainy / Cloudy): ").strip().lower()
homework = input("Is Your Homework Done? ( Yes / No): ").strip().lower()

print("")
print("=== Your Plan For [day] ===")
print("-" * 35)

if day in ("Saturay", "Sunday"):
    print("Day Type : Weekend - Enjoy Your Free Time!")

elif day == ("Monday"):
    print("Day Type : First Day Of The Week. Pack Your Weekly Planner.")

elif day == ("Friday"):
    print("Day Type : Last Day Of School. Return Library Books Today.")

elif day in ("Tuesday", "Wedsnday" , "Thursday"):
    print("Day Type : Regular School Day. Stay Focused!")

else: 
    print("Day Not Recognised. Please Check The Spelling Again.")

if weather == "sunny" and homework == "yes":
    print("After School : Head To The Park - Great Weather And Homework Is Done!")

if weather == "rainy" or weather == "cloudy":
    print("Weather Tip : Pack Your Umbrella - It May Be Wet Outside.")

if not homework == "yes":
    print("Homework Not Done Yet - Finish It Before Going Outside.")

if weather == "rainy" and not homework == "yes":
    print("Best Plan : Stay In, Finish Your Homework, Then Watch Your Favorite Show!")

elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):
    print("Best Plan : All Set For A Great School Day - You're Prepared!")

elif day in ("Sturday", "Sunday") and weather == "sunny":
    print("Best Plan : Perfect Weekend Weather - Go Have Fun Outside!")

else:
    print("Best Plan : Take It One Step At A Time - You've Got This!")

print("")
print("Plan Complete! Have A Wonderful Day!")