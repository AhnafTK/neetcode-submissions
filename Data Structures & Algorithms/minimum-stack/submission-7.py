class MinStack:

    def __init__(self):
        self.stack = []
        

    # values are pushed in pairs (value, min)
    # when pushing 1 to [], there is no min so [(1,1)]
    # when pushing 2 to [(1,1)], 2 > 1, so 1 stays min [(2,1)]
    # when pushing 0 to [(1,1), (2,1)], 0 < 1 so [(1,1), (2,1), (0,0)]
    # this way getting min, we look at the top of stack index the min on that pair
    # when that gets popped, we instantly know the next min, which is 1

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.stack.append([val, val])
        else:
            top_min = self.stack[-1][1]
            self.stack.append([val, min(val, top_min)])

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
        
