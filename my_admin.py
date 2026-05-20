from administrator import Admin, User, Privileges

adminVasya = Admin('Вася', 'Петровичев', 'Васильевич', 'adminvasya@email.com', 'EN')
adminVasya.privileges.show_privileges()
