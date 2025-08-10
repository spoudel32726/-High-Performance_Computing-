import timeit
import numpy as np  # For potential extension, but base uses list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def create_linked_list(n):
    head = Node(0)
    current = head
    for i in range(1, n):
        current.next = Node(i)
        current = current.next
    return head

def sum_linked_list(head):
    total = 0
    current = head
    while current:
        total += current.data
        current = current.next
    return total

def sum_array(arr):
    return sum(arr)  # Or np.sum(arr) for NumPy array

def main():
    # Setup
    n = 10**6
    linked_head = create_linked_list(n)
    arr = list(range(n))  # Contiguous array-like structure

    # Timings
    time_linked = timeit.timeit(lambda: sum_linked_list(linked_head), number=1)
    time_array = timeit.timeit(lambda: sum_array(arr), number=1)

    print(f"Linked list sum time: {time_linked}s")
    print(f"Array sum time: {time_array}s")

if __name__ == "__main__":
    main()