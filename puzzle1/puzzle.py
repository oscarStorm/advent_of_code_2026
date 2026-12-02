data = open("data.txt", "r")
table = data.readlines()
data.close()




id_table = {}
def find_gizmos():

    for number in table:
        
        number = number.strip()

        if id_table.get(number,0) == 0:
            id_table[number] = 1
        else:
            id_table[number] += 1

    sort = dict(sorted(id_table.items(), key=lambda pair: pair[1], reverse = True))
    print(sort)
find_gizmos()



