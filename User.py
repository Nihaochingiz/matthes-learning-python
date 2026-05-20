class User():
    def __init__(self, first_name, last_name, middle_name, email, language, login_attempts):
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.email = email
        self.language = language
        self.login_attempts = login_attempts


    def get_info(self):
        print(self.first_name)
        print(self.last_name)
        print(self.middle_name)
        print(self.email)
        print(self.language)

    def greet_user(self):
        return f'Hello {self.first_name} {self.last_name}'

    def increment_login_attempts(self):
        self.login_attempts  = self.login_attempts + 1

    def reset_login_attempts(self):
        self.login_attempts = 0


sergey = User ("Sergey", "Petrov", "Sergeyevuch", "sergey@email.ru", 'RU', 5)

# sergey.get_info()
# print(sergey.greet_user())


sergey.increment_login_attempts()
sergey.increment_login_attempts()
sergey.increment_login_attempts()
sergey.increment_login_attempts()
print(sergey.login_attempts)
sergey.reset_login_attempts()
print(sergey.login_attempts)


