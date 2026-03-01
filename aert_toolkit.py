# Part A: Stack ADT

class StackADT:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# Part B: Factorial (Recursive)


def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Fibonacci (Naive + Memo) with Call Counter


naive_calls = 0
memo_calls = 0

def fib_naive(n):
    global naive_calls
    naive_calls += 1

    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, memo={}):
    global memo_calls
    memo_calls += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
        return n

    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


 
# Part C: Tower of Hanoi
 

def hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    hanoi(n - 1, auxiliary, source, destination)


 
# Part D: Recursive Binary Search
# Using Stack to store mid indices


def binary_search(arr, key, low, high, stack):
    if low > high:
        return -1

    mid = (low + high) // 2
    stack.push(mid)

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1, stack)
    else:
        return binary_search(arr, key, mid + 1, high, stack)

 
# Main Function (All Test Cases)
 

if __name__ == "__main__":

    print("----- Factorial Test Cases -----")
    for n in [0, 1, 5, 10]:
        print(f"factorial({n}) =", factorial(n))

    print("\n----- Fibonacci Test Cases -----")
    for n in [5, 10, 20, 30]:

        naive_calls = 0
        memo_calls = 0

        naive_result = fib_naive(n)

        # reset memo dictionary for fair counting
        memo_calls = 0
        memo_result = fib_memo(n, {})

        print(f"\nn = {n}")
        print("Naive Fibonacci:", naive_result)
        print("Naive Calls:", naive_calls)
        print("Memoized Fibonacci:", memo_result)
        print("Memo Calls:", memo_calls)

    print("\n----- Tower of Hanoi (N = 3) -----")
    hanoi(3, 'A', 'B', 'C')

    print("\n----- Recursive Binary Search -----")

    arr = [1, 3, 5, 7, 9, 11, 13]

    for key in [7, 1, 13, 2]:
        stack = StackADT()
        index = binary_search(arr, key, 0, len(arr) - 1, stack)

        print(f"\nSearching for {key}")
        print("Index:", index)

        print("Mid indices visited:", end=" ")
        while not stack.is_empty():
            print(stack.pop(), end=" ")
        print()

    # Empty array test
    print("\nEmpty Array Test:")
    stack = StackADT()
    print("Index:", binary_search([], 5, 0, -1, stack))