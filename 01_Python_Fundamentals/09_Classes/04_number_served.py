# 9-4. Number Served: Start with your program from Exercise 9-1 Add an 
#                     attribute called number_served with a default value
#                     of 0. 
# Create an instance called restaurant from this class. 
# Print the number of customers the restaurant has served, and 
# then change this value and print it again.
# Add a method called set_number_served() that lets you set the number of
# customers that have been served. Call this method with a new number and
# print the value again.
# Add a method called increment_number_served() that lets you increment 
# the number of customers who’ve been served. Call this method with any 
# number you like that could represent how many customers were served in,
# say, a day of business.



class Restaurant:
    """A simple Model to represent a Restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Intializes the attributes of the restaurant instance."""

        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """Prints information about restaurant."""

        print(f"The Restaurant Name is: {self.restaurant_name}")
        print(f"The Cuisine Type is: {self.cuisine_type}")

    def open_restaurant(self):
        """Prints that the restaurant is open."""

        print("The restaurant is open....")

    def set_number_served(self, customers):
        """Updates the no.of customers served."""

        self.number_served = customers

    def increment_number_served(self, served_customers):
        """Increment the number of customers served."""

        self.number_served += served_customers


restaurant = Restaurant("Hotel Lotus", "Continental")

# Print the default number of customers served.
print(f"The no.of customer served: {restaurant.number_served}.")

# Directly change the number of customers served.
restaurant.number_served = 15
print(f"The no.of customer served: {restaurant.number_served}.")

# Set the number of customers served using the method.
restaurant.set_number_served(30)
print(f"The no.of customer served: {restaurant.number_served}.")

# Increment the number of customers served.
restaurant.increment_number_served(21)
print(f"The no.of customer served: {restaurant.number_served}.")

