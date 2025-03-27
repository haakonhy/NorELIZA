import sys
import time

def slow_print(text, delay=0.05):
    """
    Prints the given text one character at a time with a slight delay.

    Args:
        text (str): The text to print.
        delay (float): The delay in seconds between each character. Default is 0.05.
    """
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # Move to the next line after printing the text
