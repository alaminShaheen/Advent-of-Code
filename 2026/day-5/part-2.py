from collections import deque


def take_input():
    barcodes = []
    with open("input.txt", "r") as f:
        line = f.read()
    return list(map(lambda x: x[1:-1],line.split(" ")))

def solve(buttons):
    all_nums = set()
    queue = deque(["0"])

    while queue:
        current = queue.popleft()
        for button in buttons:
            if validity_check(current, button):
                new_current = button_solver(button, current)
                if len(new_current) > 4 or new_current in all_nums:
                    continue
                all_nums.add(new_current)
                queue.append(new_current)
    return sum(list(map(int, all_nums)))


def button_solver(button, current):
    if button == "bksp":
        return current[:-1] if current[:-1] else "0"
    elif button == "oct":
        return format(int(current), "o")
    elif "->" in button:
        from_num, to_num = button.split("->")
        return current.replace(from_num, to_num)
    elif button.startswith("/"):
        divisor = int(button[1:])
        return str(int(current) // divisor)
    elif button.startswith("*"):
        multiplier = int(button[1:])
        return str(int(current) * multiplier)
    else:
        return str(int(current + button)) if current != "0" else button

def validity_check(current, button):
    if button.startswith("/"):
        return current != "0"
    return True

print(solve(take_input()))