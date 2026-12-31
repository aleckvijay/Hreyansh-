temperature = int(input("Enter today's temperature in celcius: "))


if temperature < 20:
    outfit = "jacket"
    print("It is cold today.")
    print("Wear a" , outfit)
else
   outfit = "T-shirt" 
   print("It is warm today.")
   print("Wear a" , outfit)


is_raining = input("Is it  raining today (yes/no): ")


if is_raining == "yes":
    print("bring a umbrella.") 


wind_speed = int(input("Enter the wind speed (km/h): "))


if wind_speed > 30:
    needs_windbreaker = "yes"
    