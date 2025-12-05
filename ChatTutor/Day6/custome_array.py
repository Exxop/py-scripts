import ctypes

class CustomArray:
    """A simplified dynamic array implementation (like Python's list)"""
    
    def __init__(self):
        self._n = 0                 # Count of actual elements
        self._capacity = 1          # Default capacity -- number of elements the array can hold before needing a resize
        self._A = self._make_array(self._capacity)


    # ============== Internal Helpers ==============# 
    def _make_array(self, size):
        """Allocate a new array in memory."""
        return (size * ctypes.py_object)()


    def _resize(self, new_cap):
        """Resize internal array to new capacity."""
        B = self._make_array(new_cap)
        for i in range(self._n):
            B[i] = self._A[i]  
        self._A = B
        self._capacity = new_cap


    # =============== Core List-lie Operations =========== #
    def __len__(self):
        return self._n


    def __getitem__(self, index):
        if not 0 <= index < self._n:
            raise IndexError("Index out of bounds")
        return self._A[index]


    def __setitem__(self, index, value):
        if not 0 <= index < self._n:
            raise TypeError("Index out of bounds")
        self._A[index] = value


    def append(self, value):
        """Add an element to the end."""
        if self._n == self._capacity:
            self._resize(2 * self._capacity)  # double capacity
        self._A[self._n] = value
        self._n += 1
    
    
    def insert(self, index, value):
        """Insert value at given index (shifts elements right)."""
        if not 0 <= index <= self._n:
            raise TypeError("Index out of bounds")
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        for i in range(self._n, index, -1):   # shift right
            self._A[i] = self._A[i -1 ]
        self._A[index] = value
        self._n += 1

    
    def remove(self, value):
        """Remove first occurance of value (shift left)"""
        for i in range(self._n):
            if self._A[i] == value:
                for j in range(i, self._n - 1):  # shift left
                    self._A[j] = self._A[j + 1]
                self._A[self._n - 1] = None
                self._n -= 1
                return
        raise ValueError("f{value} not found in array")


    def find(self, value):
        """Return index of first occurance or -1 if not found."""
        for i in range(self._n):
            if self._A[i] == value:
                return i
        return -1 

    
    def clear(self):
        """Remove all elements"""
        self._A = self._make_array(1)
        self._capacity = 1
        self._n = 0


    def __iter__(self):
        """Enable iteration (for x in array)"""
        for i in range(self._n):
            yield self._A[i]


    def __str__(self):
        return "[" + ", ".join(str(self._A[i]) for i in range(self._n)) + "]"





### ================== Stack Implementation ================== ##

class Stack:
    """Stack built on top of CustomArray (LIFO sturcture)"""

    def __init__(self):
        self._data = CustomArray()  # composition

    
    def push(self, item):
        """Add an item to the top."""
        self._data.append(item)

    
    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        top_item = self._data[self._data._n - 1]
        self._data._n -= 1   # just reduce the count, no need to shift
        return top_item

    
    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data[self._data._n - 1]


    def is_empty(self):
        return len(self._data) == 0


    def size(self):
        return len(self._data)

    def __str__(self):
        return "Stack(top → bottom): " + str([self._data[i] for i in range(self._data._n - 1, -1, -1)])

s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)        # Stack(top → bottom): [30, 20, 10]

print(s.pop())  # 30
print(s.peek()) # 20
print(s.size()) # 2




### ================== Queue Implementation ================== ##

class Queue:
    """Queue built on top of  CustomeArray ( FIFO structure)"""
    def __init__(self):
        self._data = CustomArray()


    def enqueue(self, item):
        """Add an item to the end (tail)"""
        self._data.append(item)


    def dequeue(self):
        """Remove and return the first item (head)"""
        if self.is_empty():
            raise IndexError("Queue is empty")
        front = self._data[0]
        self._data.remove(front)   # shifts element to left
        return front

    
    def peek (self):
        """Return the first item without removing."""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data[0]


    def is_empty(self):
        return len(self._data) == 0

    
    def size(self):
        return len(self._data)


    def __str__(self):
        return f"Queue(front → back): " + str(self._data)

q = Queue()
q.enqueue("A")
q.enqueue("B")
q.enqueue("C")
print(q)         # Queue(front → back): [A, B, C]

print(q.dequeue()) # A
print(q.peek())    # B
print(q.size())    # 2