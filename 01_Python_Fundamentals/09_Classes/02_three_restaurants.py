# 9-2. Three Restaurants: Start with your class from Exercise 9-1 Create
#                         three different instances from the class, and 
#                         call describe_restaurant() for each instance.


# Restaurant Class.
class Restaurant:
    """A simple Model to represent a Restaurant."""
    
    def __init__(self, restaurant_name, cuisine_type):
        """Intializes the attributes of the restaurant instance."""

        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Returns information about restaurant."""

        info = (
            f"The Restaurant Name is: {self.restaurant_name} "
            f"\nThe Cuisine Type is: {self.cuisine_type}"
        )
        return info

    def open_restaurant(self):
        """Returns that the restaurant is open."""

        return "The restaurant is open...."


# Creates 3 restaurant instances from Restaurant Class.
restaurant_1 = Restaurant("Hotel Lotus", "Continental")
restaurant_2 = Restaurant("Hotel Hot Buket", "Non-Vegetarian")
restaurant_3 = Restaurant("Hotel Naraya", "Vegetarian")

print(restaurant_1.describe_restaurant())
print(restaurant_2.describe_restaurant())
print(restaurant_3.describe_restaurant())