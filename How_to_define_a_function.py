print(f"Lets create and execute a function: ")
def calculate_area (length, width): #this defined function wont be executed but stored in computers memory.
    #Function body starts here
    area = length * width 

    #Return the result
    return area 

print("Calling the function")
result = calculate_area(5, 3) #the funtion body will start executing from here 
print(f"Area: {result}") #Output: Area: 15



def create_profile(first_name, last_name, age):
    profile = f"{first_name} {last_name} , Age: {age}"
    return profile

#Positional arguments - order matters!
result = create_profile(" John", "Doe", 25)
print(result) # Output: John Doe, Age: 25

# Wrong order = wrong result
result2 = create_profile(25, "John", "Doe")
print(result2)  #Output: 25 John, Age: Doe (broken!)