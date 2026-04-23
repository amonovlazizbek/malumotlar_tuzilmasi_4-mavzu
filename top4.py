class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, prev_data, new_data):
        current = self.head

        while current and current.data != prev_data:
            current = current.next

        if current is None:
            print(f"{prev_data} topilmadi!")
            return

        new_node = Node(new_data)
        new_node.next = current.next
        current.next = new_node

    def delete(self, data):
        current = self.head

        if current and current.data == data:
            self.head = current.next
            return

        prev = None

        while current and current.data != data:
            prev = current
            current = current.next

        if current is None:
            print(f"{data} topilmadi!")
            return

        prev.next = current.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")