from unittest import TestCase
from Manage_Users import Manage_Users
from Notifications import *


class TestNotify(TestCase):
    # not orignal test just a script for eye check
    def test_notify(self):
        user=Manage_Users()
        user.login('jhon', '932')
        username=user.username
        ls=LibrianObserver(username)
        notification=Notify()
        notification.register(ls)
        notification.notify("bom2")
        assert(True)




