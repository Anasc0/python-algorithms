"""Stack-based solution for validating bracket sequences."""


def is_valid_parentheses(value: str) -> bool:
    """Return whether every bracket is closed in the correct order.

    Time complexity: O(n). Additional space: O(n).
    """
    stack: list[str] = []
    pairs = {")": "(", "}": "{", "]": "["}
    opening = set(pairs.values())

    for char in value:
        if char in opening:
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            return False

    return not stack


class Solution:
    """LeetCode-compatible wrapper."""

    def isValid(self, s: str) -> bool:  # noqa: N802 - external platform API
        return is_valid_parentheses(s)
