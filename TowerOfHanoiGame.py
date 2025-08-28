def display_towers(towers):
    max_height = max(len(t) for t in towers)
    print()
    for level in range(max_height - 1, -1, -1):
        for tower in towers:
            if len(tower) > level:
                print(f" {tower[level]} ", end=' ')
            else:
                print(" | ", end=' ')
        print()
    print("─── ─── ───")
    print(" 1   2   3\n")

def is_valid_move(towers, from_col, to_col):
    if not towers[from_col]:
        return False
    if not towers[to_col] or towers[from_col][-1] < towers[to_col][-1]:
        return True
    return False

def check_win(towers, num_disks):
    return towers[2] == list(range(num_disks, 0, -1))

def get_valid_input(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            val = int(value)
            if 1 <= val <= 3:
                return val - 1
        print("❌ Invalid input! Please enter a number between 1 and 3.")


def play_hanoi():
    print("🎮 Welcome to the Tower of Hanoi Game!")
    print("Instructions:")
    print("- Move all disks from Tower 1 to Tower 3 ONLY.")
    print("- A larger disk cannot be placed on top of a smaller disk.\n")

    while True:
        num_disks_input = input("Enter number of disks (e.g. 3): ")
        if num_disks_input.isdigit() and int(num_disks_input) > 0:
            num_disks = int(num_disks_input)
            break
        print("❌ Please enter a valid positive number.")

    towers = [list(range(num_disks, 0, -1)), [], []]
    move_count = 0

    while not check_win(towers, num_disks):
        display_towers(towers)

        from_col = get_valid_input("Move FROM tower (1-3): ")
        to_col = get_valid_input("Move TO tower (1-3): ")

        if is_valid_move(towers, from_col, to_col):
            disk = towers[from_col].pop()
            towers[to_col].append(disk)
            move_count += 1
        else:
            print("❌ Invalid move! Can't place a larger disk on a smaller one.")

    display_towers(towers)
    print(f"🎉 You solved it in {move_count} moves! All disks are in Tower 3. Well done! 🎉")


if __name__ == "__main__":
    play_hanoi()
