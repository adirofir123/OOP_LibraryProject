from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def notify(self,book):
        pass

class LibrianObserver(Observer): # use for register in Notify
    def __init__(self,name):
        self.name=name
    def notify(self,book):
        print(self.name+ " please get notice that the book: "+ book+" return, please check the waiting list for these book ")

# in notify neet to set the book that return but still have a waiting list
# LibrianObserver(Observer) need the name of current username get by username object  see the test for example
#need to be call only if someone still wating for checking list
class Notify:
    def __init__(self):
        self.observers=[]
    def register(self,observer):
        self.observers.append(observer)
    def unregister(self,observer):
        self.observers.remove(observer)
    def notify(self,book):
        for observer in self.observers:
            observer.notify(book)

