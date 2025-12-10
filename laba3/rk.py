# x1, y1 = int(input()), int(input())
# x2, y2 = int(input()), int(input())

# print(((x1 > 0) == (x2 > 0)) and ((y1 > 0) == (y2 > 0)))




answer = 1
while (x := int(input())) != 0:

    orig = abs(x)
    copy_x = abs(x)
    reverse_num = 0
    while copy_x > 0:
        last_digit = copy_x % 10
        reverse_num = reverse_num * 10 + last_digit
        copy_x //= 10
    if reverse_num == orig and orig > 10:
        answer *= orig
        print('polindrom')
print(answer)