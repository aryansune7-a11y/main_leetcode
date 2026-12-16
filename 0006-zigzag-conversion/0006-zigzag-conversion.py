class Solution:
    def convert(self, s: str, numRows: int) -> str:

        if numRows == 1:
            return s

        rows = [[] for i in range(numRows)]

        currRow = 0
        direction = 1

        for ch in s:

            rows[currRow].append(ch)

            if currRow == 0:
                direction = 1

            elif currRow == numRows - 1:
                direction = -1

            currRow += direction

        ans = ""

        for row in rows:
            ans += "".join(row)

        return ans
