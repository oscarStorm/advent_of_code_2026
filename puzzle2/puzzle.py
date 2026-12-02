f = open("data.txt", "r")
data = f.read().strip()

f.close()
transform = {1:5, 2:4, 3:3, 4:2, 5:1}

def robot_moves():
    
    overall_map = ["r", "o", "y", "g", "b", "v"]
    old_spot = 0;
    distance = 0
    for input in robot_moves_optimized():

        new_spot = overall_map.index(input)

        if new_spot > old_spot:
            distance += new_spot - old_spot
            old_spot = new_spot
        elif new_spot < old_spot:
            distance += transform[old_spot - new_spot]
            old_spot = new_spot
        elif new_spot == old_spot:
            distance += 6
    print(distance)

def robot_moves_optimized():
    overall_map = ["r", "o", "y", "g", "b", "v"]
    current_letter = 0
    updated_string = ""
    l1 = []
    l2 = []
    l3 = []
    l4 = []
    l5 = []
    l6 = []
    for char in data:
        if char == "r":
            l1.append(char)
        elif char == "o":
            l2.append(char)
        elif char == "y":
            l3.append(char)
        elif char == "g":
            l4.append(char)
        elif char == "b":
            l5.append(char)
        elif char == "v":
            l6.append(char)

    updated_list = l1+l6+l5+l4+l3+l2
    #print(updated_list)

    for char in updated_list:
        updated_string += char
    return updated_string

robot_moves()


