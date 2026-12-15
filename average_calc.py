#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 14th december, 2026
# This program calculate the average list of number
# in a randomized arrays list that is in a range of 1 to 100
# and prints out the result of the operation

import random
import constants


def main():

    # Declare a list of integers
    list_of_int = []

    # Generate 10 random numbers between 1 and 100 and store them
    for _ in range(constants.MAX_ARRAY_SIZE):
        num = random.randint(constants.MIN_NUM + 1, constants.MAX_NUM)
        list_of_int.append(num)

    # Print the numbers to the console
    print("Generated numbers:", list_of_int)

    # Calculate the sum using a loop (no built-in sum() or mean() functions)
    total_sum = 0
    for num in list_of_int:
        total_sum += num

    # Calculate and display the average
    average = total_sum / constants.MAX_ARRAY_SIZE
    print("Average:", average)


if __name__ == "__main__":
    main()
