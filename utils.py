from string import ascii_letters, digits, punctuation
import random


def generate_password(letters,integers,symbols):
    temp_password = []

    for i in range(letters):
        temp_password  += random.choices(ascii_letters)

    for i in range(integers):
        temp_password  += random.choices(digits)
    for i in range(letters):
        temp_password  += random.choices(punctuation)
    final_password = ''.join(temp_password)
    return final_password
    