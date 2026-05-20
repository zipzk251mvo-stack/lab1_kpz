class UserProcessor:
    def process(self, name, age, role):
        if age < 18:
            print("Access denied")
            return False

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


processor = UserProcessor()
processor.process("Vladislav", 20, "admin")
processor.process("Anton", 16, "user")