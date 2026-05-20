class UserProcessor:
    def process(self, name, age, role):
        if age < 18:
            print("Access denied")
            return False

        if role not in ["admin", "user"]:
            print("Unknown role")
            return False

        print("Processing " + role + ": " + name)
        print("Connecting to database...")
        print("Saving " + role + " data...")
        print("Sending welcome email...")
        return True


processor = UserProcessor()
processor.process("Vladislav", 20, "admin")
processor.process("Anton", 16, "user")