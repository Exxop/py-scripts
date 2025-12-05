class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None 
        self.prev = None 

    def __repr__(self):
        return f"Node {self.data}"



class DoublyLinkedList:
    def __init__(self):
        self.head = None 
        self.tail = None 


    def append(self, data):
        """Add node to the end"""
        new_node = Node(data)
        if not self.head:
            self.head  = self.tail = new_node
            return 

        self.tail.next = new_node
        new_node.prev = self.tail 
        self.tail = new_node

    
    def prepend(self, data):
        """Add node to the beginning."""
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
            return 


        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node


    def delete(self, key):
        """Delete first occurence of key"""
        current = self.head 
        while current:
            if current.data == key:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail =current.prev 
                return 
            current = current.next 

    def traverse_forward(self):
        current = self.head 
        while current:
            print(current.data, end=" -> ")
            current = current.next 
        print("None")

    def traverse_backward(self):
        current = self.tail 
        while current:
            print(current.data, end=" -> ")
            current = current.prev 
        print("None")


    def __str__(self):
        result = []
        current = self.head 
        while current:
            result.append(str(current.data))
            current = current.next 
        return " <-> ".join(result)




if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.append(10)
    dll.append(20)
    dll.append(30)
    dll.prepend(5)

    print("List:", dll)
    dll.traverse_forward()
    dll.traverse_backward()

    dll.delete(20)
    print("\nAfter deleting 20:")
    dll.traverse_forward()
