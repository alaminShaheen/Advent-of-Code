from collections import defaultdict

def take_input():
    with open("input.txt", "r") as f:
        paramters = f.read().splitlines()
        seed = paramters[0].split(" ")[1]
        password_start_index = int(paramters[1].split(": ")[1])
        password_len = int(paramters[2].split(": ")[1])
    return seed, password_start_index, password_len    

def solve(seed, password_start_index, password_len):
    step = 1
    password = list(seed)
    
    while len(password) < password_start_index + password_len:
        chars_to_append = []
        for index in range(step - 1, 2 * step - 1):
            chars_to_append.append(password[index])
        password += chars_to_append[::-1]
        step += 1
    return "".join(password[password_start_index - 1:password_start_index - 1 + password_len])

print(solve(*take_input()))