
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for char in s:
            # Opening bracket: push onto stack
            if char in '([{':
                stack.append(char)

            # Closing bracket
            else:
                if not stack:
                    return False

                if stack.pop() != pairs[char]:
                    return False

        # Valid only if no opening brackets remain
        return len(stack) == 0
