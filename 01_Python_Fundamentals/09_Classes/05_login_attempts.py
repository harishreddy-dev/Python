# 9-5. Login Attempts: Add an attribute called login_attempts to your User
#                      class from Exercise 9-3 (page 162). Write a method
#                      called increment_login_attempts() that increments
#                      the value of login_attempts by 1. Write another 
#                      method called reset_login_attempts() that resets 
#                      the value of login_attempts to 0.
# Make an instance of the User class and call increment_login_attempts()
# several times. Print the value of login_attempts to make sure it was 
# incremented properly, and then call reset_login_attempts(). 
# Print login_attempts again to make sure it was reset to 0.


class User:
    """A simple Model to represent a User."""

    def __init__(self, first_name, last_name, gender, age):
        """Intializes the attributes of a user instance."""

        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.age = age
        self.login_attempts = 0

    def describe_user(self):
        """Prints user details."""

        print(f"your first name: {self.first_name}")
        print(f"your last name: {self.last_name}")
        print(f"your gender: {self.gender}")
        print(f"your age: {self.age}")

    def greet_user(self):
        """Prints a greeting message."""
        
        print(f"Hello, {self.first_name}...\n")

    def increment_login_attempts(self):
        """Increments the value of login_attempts by 1."""
        
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Resets the value of login_attempts to 0."""

        self.login_attempts = 0


user = User("Harish", "Pothireddy", "Male", 19)

user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()

print(f"No.of login attempts: {user.login_attempts}")

user.reset_login_attempts()

print(f"No.of login attempts: {user.login_attempts}")

