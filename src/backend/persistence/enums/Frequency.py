from enum import Enum


class Frequency(Enum):
    EVERYTIME = 1
    SOMETIMES = 2
    RARELY = 3


# print(Frequency.EVERYTIME)        # Output: Frequency.EVERYTIME
# print(Frequency.EVERYTIME.name)   # Output: EVERYTIME
# print(Frequency.EVERYTIME.value)  # Output: 1
