# COUNT
class MyList:
    def __init__(self):
        self.data = []

    def count(self, value):
        sanoq = 0
        for item in self.data:
            if item == value:
                sanoq += 1
        return sanoq

    def show(self):
        print(self.data)

lst = MyList()

lst.data = [1, 2, 3, 2, 4, 2, 5]
lst.show()

print(lst.count(2))   
print(lst.count(4)) 
print(lst.count(10))  
