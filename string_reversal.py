user_input = input("Enter a string to reverse: ")

def reversed_string(user_input):
    return user_input[::-1]

result = reversed_string(user_input)
print(f'Reversed String: {result}')