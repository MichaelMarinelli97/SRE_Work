PC_values = {
    "cpu" : 70,
    "memory" : 55,
    "disk" : 80
}

for x,y in PC_values.items():
    if((y) > 75):
        print(f"{x} is {y}, this is too high")
    else:
        print(f"{x} is {y}, this is okay")

    