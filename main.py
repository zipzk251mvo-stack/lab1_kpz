MIN_AGE = 18
ROLE_ADMIN = "admin"
ROLE_USER = "user"


class UserProcessor:
    def process(self, name, age, role):
        if age < MIN_AGE:
            print("Access denied")
            return False

        if role == ROLE_ADMIN:
            print("Processing admin: " + name)
            print("Connecting to database...")
            print("Saving admin data...")
            print("Sending welcome email...")
        elif role == ROLE_USER:
            print("Processing user: " + name)
            print("Connecting to database...")
            print("Saving user data...")
            print("Sending welcome email...")
        else:
            print("Unknown role")
            return False

        return True


processor = UserProcessor()
processor.process("Vladislav", 20, ROLE_ADMIN)
processor.process("Anton", 16, ROLE_USER)