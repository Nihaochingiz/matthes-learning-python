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

class Privileges():
    def __init__(self, privileges: list):
        self.privileges = privileges

    def show_privileges(self):
        print('Привилегии админимстратора:')
        for privilege in self.privileges:
            print(f'{privilege}')

class Admin(User):
    def __init__(self, first_name, last_name, middle_name, email, language, login_attempts = 0):
        super().__init__(first_name, last_name, middle_name, email, language,login_attempts)
        self.privileges =  Privileges([
            "разрешено добавлять сообщения",
            "разрешено удалять пользователей",
            "разрешено банить пользователей"
        ]
        )

if __name__ == '__main__':
    sergey = User ("Sergey", "Petrov", "Sergeyevuch", "sergey@email.ru", 'RU', 5)
    adminPetya = Admin('Петя', 'Васильев', 'Петрович', 'admin@email.com', 'RU')
    adminPetya.privileges.show_privileges()
