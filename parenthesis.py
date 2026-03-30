s = input("Give a parenthesis string: ")

stack = [-1]
max_length = 0

for i in range(len(s)):
    if s[i] == '(':
        stack.append(i)
    else:
        stack.pop()

        if len(stack) == 0:
            stack.append(i)
        else:
            length = i - stack[-1]
            if length > max_length:
                max_length = length

print(max_length)

# Time Complexity: O(n) & Space Complexity: O(n)


s = input()

left = right = 0
max_length = 0

# Left to Right
for c in s:
    if c == '(':
        left += 1
    else:
        right += 1

    if left == right:
        max_length = max(max_length, 2 * right)
    elif right > left:
        left = right = 0

# Right to Left
left = right = 0

for c in reversed(s):
    if c == '(':
        left += 1
    else:
        right += 1

    if left == right:
        max_length = max(max_length, 2 * left)
    elif left > right:
        left = right = 0

print(max_length)

# Time Complexity: O(n) & Space Complexity: O(1)