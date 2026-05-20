class UserValidator:
    def is_valid_age(self, age):
        if age < 18:
            print("Access denied")
            return False
        return True


class UserProcessor:
    def process(self, name, age, role):
        if role == "admin":
            print("Processing admin: " + name)
            print("Connecting to database...")
            print("Saving admin data...")
            print("Sending welcome email...")
        elif role == "user":
            print("Processing user: " + name)
            print("Connecting to database...")
            print("Saving user data...")
            print("Sending welcome email...")
        else:
            print("Unknown role")
            return False

        return True


validator = UserValidator()
processor = UserProcessor()

if validator.is_valid_age(20):
    processor.process("Vladislav", 20, "admin")
if validator.is_valid_age(16):
    processor.process("Anton", 16, "user")