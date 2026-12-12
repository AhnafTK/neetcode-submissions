class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                curr_val = board[r][c]
        
                if curr_val == ".":
                    continue
                if curr_val in rows[r] or curr_val in cols[c] or curr_val in squares[(r // 3, c // 3)]: return False
                cols[c].add(curr_val)
                rows[r].add(curr_val)
                squares[(r // 3, c // 3)].add(curr_val)
        return True