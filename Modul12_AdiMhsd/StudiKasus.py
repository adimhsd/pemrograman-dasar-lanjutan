class Logger:
    def log(self, message):
        print(f"Logging message: {message}")

class Authenticator:
    def authenticate(self, username, password):
        if username == "admin" and password == "1234":
            print("Authentication successful")
        else:
            print("Authentication failed")

class Application(Logger, Authenticator):
    def run(self):
        self.log("Starting application")
        self.authenticate("admin", "1234")

app = Application()
app.run()
