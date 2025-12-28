names = []

while True:
    try:
        name = input("Name: ")
        names.append(name)
    except EOFError:
        break

if len(names) > 2:
    print("\nAdieu, adieu, to ", end="")
    for i in range(len(names) - 1):
        print(f"{names[i]}, ", end="")
    print(f"and {names[len(names) - 1]}")
elif len(names) == 2:
    print(f"\nAdieu, adieu, to {names[0]} and {names[1]}")
else:
    print(f"\nAdieu, adieu, to {names[0]}")
