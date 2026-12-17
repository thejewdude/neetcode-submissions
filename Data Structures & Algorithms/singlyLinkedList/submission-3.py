class Node:
  def __init__(self, value: int, next: Node = None):
    self.value = value
    self.next = next


class LinkedList:
  def __init__(self):
    self.head = Node(value=None, next=None)
    self.tail = self.head

  def get(self, index: int) -> int:
    i = 0
    curr = self.head.next

    while i <= index and curr:
      if i == index:
        return curr.value

      curr = curr.next
      i += 1

    return -1

  def insertHead(self, val: int) -> None:
    self.head.next = Node(val, self.head.next)

    # do I need to update tail in the empty case?
    if self.tail == self.head:
      self.tail = self.head.next

    # print("insertHead", self.getValues())
    # print(f"Head: {self.head.value}, Tail: {self.tail.value}")

  def insertTail(self, val: int) -> None:
    self.tail.next = Node(val)
    self.tail = self.tail.next

    if self.head.next == None:
      self.head.next = self.tail

    print("insertTail", self.getValues())

  def remove(self, index: int) -> bool:
    # head
    # 1
    # Many
    # middle
    # tail

    # empty case

    i = 0
    prev = self.head
    curr = self.head.next

    while i <= index and curr:
      if i == index:
        prev.next = curr.next
        if self.tail == curr:
          self.tail = prev
        return True

      prev = curr
      curr = curr.next
      i += 1

    return False

  def getValues(self) -> List[int]:
    curr = self.head.next
    res = []

    while curr:
      res.append(curr.value)
      curr = curr.next

    return res
