def syntaxCheck(string):
    check = 0
    for i in string:
        if i == '(':
            check += 1
        elif i == ')':
            check -= 1
        if check < 0:
            return False
    return check == 0

print(syntaxCheck("(vasanth())"))
print(syntaxCheck("((vasanth)))"))
print(syntaxCheck("(vasanth())()"))

# Output:
# True
# False
# True