


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None    # Pointer to the next node


    def __repr__(self):
        return f"Node ({self.data})"




class LinkedList:
    def __init__(self):
        self.head = None  # Start of the list
        self.size = 0

    def is_empty(self):
        return self.head is None

    def append(self, data):
        """Add a new node at the end."""
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def prepend(self, data):
        """Add a new node at the beginning."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def find(self, value):
        """Return the first node with the given value."""
        current = self.head
        while current:
            if current.data == value:
                return current
            current = current.next
        return None

    def delete(self, value):
        """Remove the first occurrence of the value."""
        if self.is_empty():
            raise ValueError("List is empty")

        # Case 1: Deleting the head node
        if self.head.data == value:
            self.head = self.head.next
            self.size -= 1
            return

        # Case 2: Deleting any other node
        current = self.head
        while current.next and current.next.data != value:
            current = current.next

        if current.next is None:
            raise ValueError(f"{value} not found in list")

        current.next = current.next.next
        self.size -= 1

    def reverse(self):
        """Reverse the linked in place"""
        prev = None
        current = self.head
        while current:
            next_node = current.next            # store the next node
            current.next = prev                 # reverse the pointer
            prev = current                      # move prev forward
            current = next_node                 # move current forward
        self.head = prev    


    def has_cycle(self):
        """Detect if the linked list has a loop."""
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False


    @staticmethod
    def merge_sorted(list1, list2):
        dummy = Node(0)
        tail = dummy
        a, b = list1.head, list2.head 

        while a and b:
            if a.data < b.data:
                tail.next = a 
                a = a.next 
            else:
                tail.next = b 
                b = b.next 
            tail = tail.next

        tail.next = a or b 
        merged = LinkedList()
        merged.head = dummy.next
        return merged


    def __len__(self):
        """Return length of the list."""
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    
    def __str__(self):
        """Readable string representation."""
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " → ".join(values) + " → None"


    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.data))
            current = current.next
        return " → ".join(nodes) + " → None"




if __name__ == "__main__":
    # ll = LinkedList()
    # ll.append(10)
    # ll.append(20)
    # ll.append(30)
    # print(ll)  # 10 → 20 → 30 → None

    # ll.prepend(5)
    # print(ll)  # 5 → 10 → 20 → 30 → None

    # ll.delete(20)
    # print(ll)  # 5 → 10 → 30 → None

    # print("Found:", ll.find(10))  # Node(10)
    # print("Size:", len(ll))       # 3


    ll = LinkedList()
    for i in ["A", "B", "C", "E"]:
        ll.append(i)


    l2 = LinkedList()
    for i in ["D", "F", "G"]:
        l2.append(i)

    # Merge
    merged = LinkedList.merge_sorted(ll, l2)
    print("Merged:", merged)

    # Reverse
    merged.reverse()
    print("Reversed:", merged)


    # Cycle check
    print("Has cycle:", merged.has_cycle())

    # print("Before:", ll)
    # ll.reverse()
    # print("After:", ll)


 
