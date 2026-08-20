class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        print(f"{self.name} is a {self.breed}.")


labrador = Dog("Buddy", "Labrador")


class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        print(f"{self.name} is a {self.color} cat.")


siamese = Cat("Whiskers", "white")

"""Real-World Example: A simple class to represent a APIConfig, 
with attributes for api_key, AI Model, max_tokens. 
When an instance is created, it prints out the details of the configuration."""


class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        print(
            f"API Config: Key={self.api_key}, Model={self.model}, Max Tokens={self.max_tokens}"
        )


dev_config = APIConfig("12345-ABCDE", "gpt-4", 200)
prod_config = APIConfig("67890-ZYXWV", "gpt-3.5-turbo", 150)


# Data validation class example
class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True

    def validate_name(self, name):
        if not name or len(name) < 2:
            self.errors.append(f"Invalid name: {name}")
            return False
        return True

    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True

    def get_errors(self):
        return self.errors


# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

validator.validate_name("A")  # Invalid name

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']
