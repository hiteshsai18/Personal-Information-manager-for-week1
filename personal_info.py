# Hi my name is Hitesh Sai Emmaneni, my intern Id is EMP20260210-6160 and this project's title is Personal Information Manager

# Welcome message
print("*" * 50)
print("     PERSONAL INFORMATION MANAGER     ")
print("*" * 50,)
print("-" * 50)
print("  Welcome!  ")
print("-" * 50)
print()

# pre-stored info
name = "Michael P. Jackson"
age = 25
city = "New York"
hobby = "Photography"

# getting the aditional deets from the user
print("A little additinal quessionaire about yourself:")
print("-" * 50)

blanketandnetflix_food = input("What's your blanket and netflix food? ")
while blanketandnetflix_food == "":
    print("Not a valid answer! Please enter something.")
    blanketandnetflix_food = input("What's your blanket an netflix food? ")

dream_location = input("What's your dream location? ")
while dream_location == "":
    print("Nice taste! But I would like a real loaction..")
    dream_location = input("Let's try again -> What's your dream location? ")

interest = input("where does your interest lies ?(try politics/sports/entertainment) ")
while interest == "":
    print("come on, give it a try!")
    interest = input("Now, Where does your interest lies? ")

# changig into months
age_in_months = age * 12

# Displaying the complete info
print()
print("*" * 50)
print("        YOUR INFORMATION        ")
print("*" * 50)
print()

print(f"Name: {name}")
print(f"Age: {age} years ({age_in_months} months old)")
print(f"City: {city}")
print(f"Hobby: {hobby}")
print()
print(f"Favorite Food: {blanketandnetflix_food}")
print(f"Dream Location: {dream_location}")
print(f"Favorite Color: {interest}")
print()

# Goodbye message
print("-" * 50)
print("Thanks for using this program!")
print("-" * 50)

#end of the program