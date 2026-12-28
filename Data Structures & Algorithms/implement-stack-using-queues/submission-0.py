from collections import deque

class MyStack:
    # Overall Space: O(n)

    # T: O(1) 
    # M: O(1) 
    def __init__(self):
        self.queue = deque()

    # T: O(n) 
    # M: O(1) - rotation happens in place 
    def push(self, x: int) -> None:
        self.queue.append(x)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
    
    # T: O(1) 
    # M: O(1) 
    def pop(self) -> int:
        return self.queue.popleft()

    # T: O(1) 
    # M: O(1) 
    def top(self) -> int:
        return self.queue[0]

    # T: O(1) 
    # M: O(1) 
    def empty(self) -> bool:
        return not self.queue


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
