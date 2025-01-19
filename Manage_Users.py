import  csv
import  hashlib
import os

import pandas as pd

class Manage_Users:
    #make singleton
    def __init__(self):
        self.username = None
        if os.stat('user.csv').st_size == 0:# check if the cvs is empty
            self.df=pd.DataFrame(columns=['username','password']) # create columns to df
            self.df.to_csv('user.csv',index=False) #save the df as csv
        else: # if csv not empty we will create from him csv
            self.df=pd.read_csv('user.csv')

    def printdata(self):
        print(self.df)

    def give_dic(self,username,encoded_password): # return dic of user filed for df
        dic={
            "username":username,
            "password":encoded_password
        }
        return dic

    def signup(self, username, password):
        exists = (self.df["username"] == username).any()

        if not exists:
            encoded_password = hashlib.sha256(password.encode('utf-8')).hexdigest()

            self.df.loc[len(self.df)] = self.give_dic(username, encoded_password)
            self.df.to_csv('user.csv', index=False)  # Save the DataFrame to a CSV file

            print("Signup successfully")
            return "success"
        else:
            print("Username already taken")
            return "fail"

    def login(self,username,password):
        self.username=username
        encoded_password = hashlib.sha256(password.encode('utf-8')).hexdigest() # do hash to password
        match=self.df[(self.df["username"]==username) & (self.df["password"]==encoded_password)]  # return sub df, if empty the password or username incorrect
        if not match.empty:
            print("Login successfully")
            return True
        else:
            print("Login failed, user name or password incorrect")
            return False
