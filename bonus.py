class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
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

    def delete(self, data):
        current = self.head

        if not current:
            print("Ro`yxat bo`sh!")
            return

        if current.data == data:
            self.head = current.next
            return

        prev = None

        while current and current.data != data:
            prev = current
            current = current.next

        if not current:
            print("Topilmadi!")
            return

        prev.next = current.next

    def display(self):
        current = self.head

        if not current:
            print("Ro`yxat bo`sh")
            return

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

ll = LinkedList()

while True:
    print("\n===== MENU =====")
    print("1. Boshiga qo`shish")
    print("2. Oxiriga qo`shish")
    print("3. Tugunni o`chirish")
    print("4. Ro`yxatni chiqarish")
    print("5. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        value = int(input("Qiymat: "))
        ll.prepend(value)

    elif choice == "2":
        value = int(input("Qiymat: "))
        ll.append(value)

    elif choice == "3":
        value = int(input("O`chiriladigan qiymat: "))
        ll.delete(value)

    elif choice == "4":
        ll.display()

    elif choice == "5":
        print("Dastur tugadi!")
        break

    else:
        print("Noto`g`ri tanlov!")