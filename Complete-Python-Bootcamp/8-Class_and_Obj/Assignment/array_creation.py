import ctypes

class CustomList:
    def __init__(self):
        initial_capacity = 1
        self.capacity = initial_capacity
        self.size = 0
        self.array = self.__create_array(self.capacity)

    def __create_array(self,capacity):
        # Create a new refrential array with the given capacity
        return (capacity * ctypes.py_object)()

    # resize
    def __resize(self,new_capacity):
        new_array = self.__create_array(new_capacity)   #Taking new big array
        for i in range(self.size):
            new_array[i] = self.array[i]  # Old elements copied

        # now taking new 
        self.array = new_array  
        self.capacity = new_capacity

    def append(self, item):
        if self.size == self.capacity:
            self.__resize(self.capacity * 2)
        self.array[self.size] = item
        self.size += 1
    def __len__(self):
        return self.size

    def __str__(self):
        result = ""
        for i in range(self.size):
            result += str(self.array[i])
            if i != self.size-1:
                result += ", "
        return "[" + result + "]"


    def __getitem__(self, index):
        if index < 0:
            index += self.size
        if not 0 <= index <self.size:
            raise IndexError("IndexError: Index out of range.")
        return self.array[index]

    def pop(self):
        if self.size == 0:
            raise IndexError("IndexError: Index is Empty.")
        popped_item = self.array[self.size - 1]
        self.size -= 1
        return popped_item
    def clear(self):
        self.size = 0
    
    def insert(self,position,element):
        if self.size == self.capacity:
            self.__resize(self.capacity * 2)

        for index in range(self.size,position,-1):
            self.array[index] = self.array[index-1]

        self.array[position] = element
        self.size += 1

    def remove(self, value):
        if self.size == 0:
            raise IndexError("IndexError: Index is Empty.")
        for index in range(self.size):
            if self.array[index] == value:
                #left shift
                for j in range(index, self.size-1):
                    self.array[j] = self.array[j+1]
                self.size -= 1
                return
        raise ValueError("Value not found")




lst = CustomList()
for x in [5, 6, 7]:
    lst.append(x)
print(lst)
lst.clear()
print(lst)
lst.insert(0,100)
print(lst)
lst.insert(0,8)
print(lst)
lst.insert(0,19)
print(lst)

lst.remove(100)
print(lst)