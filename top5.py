class DoubleNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = DoubleNode(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def prepend(self, data):
        new_node = DoubleNode(data)

        if not self.head:
            self.head = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # 🔹 O‘chirish
    def delete(self, data):
        current = self.head

        if not current:
            print("Ro`yxat bo`sh!")
            return

        # head o‘chirilsa
        if current.data == data:
            self.head = current.next
            if self.head:
                self.head.prev = None
            return

        while current and current.data != data:
            current = current.next

        if not current:
            print(f"{data} topilmadi!")
            return

        if current.next:
            current.next.prev = current.prev

        if current.prev:
            current.prev.next = current.next

    def display_forward(self):
        current = self.head

        if not current:
            print("Ro`yxat bo`sh")
            return

        while current:
            print(current.data, end=" <-> ")
            current = current.next
        print("None")

    def display_backward(self):
        current = self.head

        if not current:
            print("Ro`yxat bo`sh")
            return

        while current.next:
            current = current.next

        while current:
            print(current.data, end=" <-> ")
            current = current.prev
        print("None")

dll = DoublyLinkedList()

dll.append(10)
dll.append(20)
dll.append(30)

dll.prepend(5)

dll.display_forward()
dll.display_backward()

dll.delete(20)

dll.display_forward()