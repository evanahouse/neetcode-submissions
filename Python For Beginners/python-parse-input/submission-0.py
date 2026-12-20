from typing import List

def read_integers() -> List[int]:
    number_string = input()
    new_list = number_string.split(",")
    res = []
    for number in new_list:
        res.append(int(number))
    return res

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
