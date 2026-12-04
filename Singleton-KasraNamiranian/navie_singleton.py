class Singleton():

    _instance = None

    def __new__(cls):
        if  cls._instance is None:
           cls._instance = super().__new__(cls)
        return cls._instance



s1 = Singleton()
s2 = Singleton()

if id(s1) == id(s2):
    print("Singleton works, both variables contain the same instance.")
    print("s1 address is :",id(s1))
    print("s2 address is :",id(s2))
else:
    print("Singleton failed, variables contain different instances.")
    print("s1 address is :",id(s1))
    print("s2 address is :",id(s2))