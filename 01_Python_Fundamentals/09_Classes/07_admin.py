# 9-7. Admin: An administrator is a special kind of user. Write a class 
#             called Admin that inherits from the User class you wrote 
#             in Exercise 9-3 or Exercise 9-5. Add an attribute privileges,
#             that stores a list of strings like "can add post", "can 
#             delete post", "can ban user", and so on. Write a method 
#             called show_privileges() that lists the administrator’s set
#             of privileges. Create an instance of Admin, and call your 
#             method.


# User Class.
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


# Admin Class.
class Admin(User):
    """Represent an administrator, a special kind of user."""

    def __init__(self, first_name, last_name, gender, age, privileges = []):
        """Initialize the user details and administrator privileges."""

        super().__init__(first_name, last_name, gender, age)
        if not privileges:
            privileges = ["can add post", "can delete post", "can ban user"]
            self.privileges = privileges
        else:
            self.privileges = privileges

    def show_privileges(self):
        """Display all privileges assigned to the administrator."""

        for privilege in self.privileges:
            print(privilege)


administrator = Admin("Harish", "Reddy", "Male", 19)

print("The privileges that the Administrator can do:")
administrator.show_privileges()