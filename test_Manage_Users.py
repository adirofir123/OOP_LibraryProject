from unittest import TestCase

from Manage_Users import Manage_Users

"""
   clean users.csv before run the first test
    run the tests by order only
    run the tests together may cause error
    
"""
class TestManage_Users(TestCase):

    def test_signup(self):
     user=Manage_Users()
     user.signup("jhon","932")
     user.printdata()# print our dataframe
     exists=(user.df["username"]=="jhon").any() # check if df contain username
     assert(exists)

    def test_login1(self):
        user =Manage_Users()
        test_flag=user.login("jhon","932")
        assert(test_flag)

    def test_login2(self):# try to connect with the wrong password
        user = Manage_Users()
        test_flag = user.login("jhon", "931")
        self.assertEqual(test_flag,False)

    def test_login3(self):# try to connect with the wrong username
        user = Manage_Users()
        test_flag = user.login("asd", "932")
        self.assertEqual(test_flag,False)

    def test_signup2(self):
        user = Manage_Users()
        user.signup("mom", "123w")
        user.printdata()  # print our dataframe
        exists = (user.df["username"] == "adir").any()  # check if df contain username
        assert (exists)

    def test_login4(self):# try to connect to adir
        user = Manage_Users()
        test_flag = user.login("mom", "123w")
        assert(test_flag)

