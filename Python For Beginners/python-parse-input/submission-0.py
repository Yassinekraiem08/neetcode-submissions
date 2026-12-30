from typing import List

def read_integers() -> List[int]:
    user_input = str(input()).split(",")

    return [int(x) for x in user_input]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
