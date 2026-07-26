# User: full name, birthdate, username, email, password, gender
class User:
    def __init__(self, full_name, birthdate, username, email, password, gender):
        # Khai bao bien can dung (private)
        self.__full_name = full_name
        self.__birthdate = birthdate
        self.__username = username
        self.__email = email
        self.__password = password
        self.__gender = gender

    # getter methods
    def get_full_name(self):
        return self.__full_name

    def get_birthdate(self):
        return self.__birthdate

    def get_username(self):
        return self.__username

    def get_pasword(self):
        return self.__password

    def get_gender(self):
        return self.__gender
    
        

    # setter methods
    # sua username (username > 6 ki tu)
    def set_username(self, username):
        if len(username) > 6:
            self.__username = username # thay doi gia tri thuoc tinh usernme
        else:
            print("User name must be longer than 6 characters")
    # sua password (password > 6 ki tu)
    def set_password(self, old_pasword, new_password):
        if old_pasword == self.__password:
            if len(new_password) > 6:
                self.__password =  new_password # thay doi gia tri thuoc tinh
            else:
                print("New password must be longer than 6 characters.")
        else:
            print("Old password is incorrect")

    # gender (male, female, other)
    def set_gender(self, gender):
        if gender in ['male', 'female', 'other']:
            self.__gender = gender # thay doi gia tri moi cho thuoc tinh gender
        else:
            print("Invalid gender. Please choose from 'male', 'female', or 'other'.")

