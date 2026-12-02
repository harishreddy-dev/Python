# 9-3. Users: Make a class called User. Create two attributes called 
#             first_name and last_name, and then create several other 
#             attributes that are typically stored in a user profile. 
#             Make a method called describe_user() that prints a summary
#             of the user’s information. Make another method called 
#             greet_user() that prints a personalized greeting to the user.
# 
# Create several instances representing different users, and call both 
# methods for each user


class User:
    """A simple Model to represent a User."""

    def __init__(self, first_name, last_name, gender, age):
        """Intializes the attributes of a user instance."""

        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.age = age

    def describe_user(self):
        """Prints user details."""

        print(f"your first name: {self.first_name}")
        print(f"your last name: {self.last_name}")
        print(f"your gender: {self.gender}")
        print(f"your age: {self.age}")

    def greet_user(self):
        """Prints a greeting message."""
        
        print(f"Hello, {self.first_name}...\n")


# Creates 3 users instances from User Class.
user_01 = User("Harish", "Pothireddy", "male", 19)
user_02 = User("Neha", "Shetty", "female", 22)
user_03 = User("Ramesh", "Sing", "male", 32)

user_01.describe_user()
user_01.greet_user()

user_02.describe_user()
user_02.greet_user()

user_03.describe_user()
user_03.greet_user()
