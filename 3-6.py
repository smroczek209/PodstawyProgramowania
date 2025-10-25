import math

print

h = float(input("Enter your height in meters: "))

d = 3.57 * math.sqrt(h)

print("Distance to the horizon is", round(d, 2), "km")

hotel_height = 20
d_hotel = 3.57 * math.sqrt(hotel_height)
print("Distance to the horizon from a 20m hotel window is", round(d_hotel, 2), "km")
