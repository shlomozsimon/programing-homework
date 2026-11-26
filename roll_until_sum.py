import random
from utilities import get_user_input


def get_target_sum():
    """Get the target sum from the user.

    Returns:
        int: The target sum the user wants to roll.
    """
    # get the target sum from the user
    target_sum = get_user_input("Enter the target sum to roll for: ", False)

    return int(target_sum)


def roll_dice():
    """Roll two six-sided dice.

    Returns:
        tuple: The values rolled on the two dice.
    """
    # roll two six-sided dice
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)

    return die1, die2


def main():
    """Roll two dice until their sum matches the target.

    Displays each roll and reports how many rolls it took
    to reach the target sum.
    """
    # explain what the program does
    print("This program rolls two 6-sided dice until their sum is a given target value.")

    # get the target sum
    target_sum = get_target_sum()

    # keep track of how many rolls it takes
    roll_count = 0
    current_sum = 0

    # keep rolling until the target sum is reached
    while current_sum != target_sum:
        die1, die2 = roll_dice()
        current_sum = die1 + die2
        roll_count += 1

        # display the results of the roll
        print(f"Roll: {die1} and {die2}, sum is {current_sum}")

    # report how many rolls it took
    print(f"Got it in {roll_count} rolls!")


if __name__ == "__main__":
    main()