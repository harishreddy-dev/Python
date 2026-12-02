# 9-6. Ice Cream Stand: An ice cream stand is a specific kind of restaurant.
#                       Write a class called IceCreamStand that inherits
#                       from the Restaurant class you wrote in Exercise 9.1
#                       or Exercise 9.4. Either version of the class will
#                       work; just pick the one you like better. Add an 
#                       attribute called flavors that stores a list of ice
#                       cream flavors. Write a method that displays these
#                       flavors. Create an instance of IceCreamStand, and
#                       call this method.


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


# IceCreamStand Class.
class IceCreamStand(Restaurant):
    """Represent an ice cream stand, a specific kind of restaurant."""

    def __init__(self,
                restaurant_name, 
                cuisine_type, 
                flavors=["Vanilla", "Chocolate", "Strawberry"]):
        """Initialize the restaurant details and available ice cream flavors."""

        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def display_flavors(self):
        """Display all available ice cream flavors."""
        
        print("The available Ice Cream Falvors:")
        for flavor in self.flavors:
            print(flavor)


icecream = IceCreamStand("Scoops", "Organic IceCream")

print(icecream.describe_restaurant())
icecream.display_flavors()
