# 9-1. Restaurant: Make a class called Restaurant. The __init__() method
#                  for Restaurant should store two attributes: a 
#                  restaurant_name and a cuisine_type. Make a method ca-
#                  -lled describe_restaurant() that prints these two pi-
#                  -eces of information, and a method called 
#                  open_restaurant() that prints a message indicating 
#                  that the restaurant is open.
# Make an instance called restaurant from your class.
# Print the two attributes individually, and then call both methods.


class Restaurant:
    """A simple Model to represent a Restaurant."""
    
    def __init__(self, restaurant_name, cuisine_type):
        """Intializes the attributes of the restaurant instance."""

        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Prints information about restaurant."""

        print(f"The Restaurant Name is: {self.restaurant_name}")
        print(f"The Cuisine Type is: {self.cuisine_type}")

    def open_restaurant(self):
        """Prints that the restaurant is open."""

        print("The restaurant is open....")


restaurant = Restaurant("Hotel Lotus", "Continental")

print(f"{restaurant.restaurant_name}")
print(f"{restaurant.cuisine_type}")

restaurant.describe_restaurant()
restaurant.open_restaurant()