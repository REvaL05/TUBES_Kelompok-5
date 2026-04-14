class Node:
    def __init__(self, nama, orang, meja, jam):
        self.nama = nama
        self.orang = orang
        self.meja = meja
        self.jam = jam
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, nama, orang, meja, jam):
        new_node = Node(nama, orang, meja, jam)

        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def cek_bentrok_meja(self, meja, jam):
        current = self.head
        while current:
            if current.meja == meja and current.jam == jam:
                return True
            current = current.next
        return False

    def delete(self, keyword):
        current = self.head
        key = keyword.lower().strip()
        meja_key = key.replace("m-", "")

        while current:
            if current.nama.lower() == key or str(current.meja) == meja_key:
                if current == self.head == self.tail:
                    self.head = None
                    self.tail = None
                elif current == self.head:
                    self.head = current.next
                    if self.head:
                        self.head.prev = None
                elif current == self.tail:
                    self.tail = current.prev
                    if self.tail:
                        self.tail.next = None
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                return True
            current = current.next

        return False

    def search(self, keyword):
        results = []
        key = keyword.lower().strip()
        meja_key = key.replace("m-", "")
        current = self.head

        while current:
            if key in current.nama.lower() or meja_key in str(current.meja):
                results.append(current)
            current = current.next

        return results

    def sort(self, by="jam"):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head

            while current.next:
                if self._should_swap(current, current.next, by):
                    current.nama, current.next.nama = current.next.nama, current.nama
                    current.orang, current.next.orang = current.next.orang, current.orang
                    current.meja, current.next.meja = current.next.meja, current.meja
                    current.jam, current.next.jam = current.next.jam, current.jam
                    swapped = True
                current = current.next

    def _should_swap(self, a, b, by):
        if by == "nama":
            return a.nama.lower() > b.nama.lower()
        elif by == "meja":
            return a.meja > b.meja
        else:
            return a.jam > b.jam

    def display(self):
        data = []
        current = self.head
        while current:
            data.append(current)
            current = current.next
        return data

    def count_reservasi(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def count_total_tamu(self):
        total = 0
        current = self.head
        while current:
            total += current.orang
            current = current.next
        return total

    def meja_pertama(self):
        if self.head:
            return f"M-{self.head.meja}"
        return "-"