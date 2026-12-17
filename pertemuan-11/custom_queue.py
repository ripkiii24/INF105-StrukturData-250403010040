class QueueNode:
    """simpul internal untuk antrean BFS"""
    def __init__(self, data):
        self.data = data
        self.next

class LinkedQueue :
    """implementasi ADT Queue berbasis Linked List dari Scratch"""
    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        return self._front is None

    def enqueque (self, data):
        new_node = QueueNode (data)
        if self.is_empty():
            self._front = new_node
        else:
            self._rear.next = new_node
        self._rear = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError ("queue underflow: antrean kosong!")
        removed_data = self._front.data
        if self._front is None:
            self._rear = None
        self._size -= 1
        return removed_data        