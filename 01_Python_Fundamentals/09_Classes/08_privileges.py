# 9-8. Privileges: Write a separate Privileges class. The class should 
#                  have one attribute, privileges, that stores a list of
#                  strings as described in Exercise 9-7. Move the 
#                  show_privileges() method to this class. Make a 
#                  Privileges instance as an attribute in the Admin class.
#                  Create a new instance of Admin and use your method to
#                  show its privileges.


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


# Privileges Class.
class Privileges:
    """A simple Model to represent Privileges."""

    def __init__(self, privileges=None):
        """Initialize the attribute for Privileges."""

        if privileges is None:
            privileges = [
                "can add post",
                "can delete post",
                "can ban user"
            ]
        self.privileges = privileges

    def show_privileges(self):
        """Display all privileges assigned to the administrator."""
    
        for privilege in self.privileges:
            print(privilege)

# Admin Class.
class Admin(User):
    """Represent an administrator, a special kind of user."""

    def __init__(self, first_name, last_name, gender, age):
        """Initialize the user details and administrator privileges."""

        super().__init__(first_name, last_name, gender, age)

# makes a Privilege instance as attribute in Admin class.
        self.privileges = Privileges()


administrator = Admin("Harish", "Reddy", "Male", 19)

# The privileges attribute stores a Privileges instance.
# Call its show_privileges() method.
print("The Administrator privileges are:")
administrator.privileges.show_privileges()

