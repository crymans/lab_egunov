import random



def quick_sort(data):
    if len(data) <= 1:
        return data
    cent_el = data[random.randint(0, len(data) - 1)]
    left, center, right = [], [], []
    for i in data:
        if i == cent_el:
            center.append(i)
        elif i < cent_el:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left) + center + quick_sort(right)

print(quick_sort([-1, -2, 1, 0]))
