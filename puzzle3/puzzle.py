f = open("data.txt", "r")

data = f.read()

f.close()

training1 = """
.#..#
.....
.....
.#..#
.....
"""

#print(data)

#print(training1)

def find_square_units():
    
    map_lines = data.strip().split("\n")
    vectors = []
    #whole map
    #print(map_lines)
    
    #keeps track of x axis
    #print(len(map_lines[0]))

    #keeps track of y axis
    #print(len(map_lines))

    line_counter = 1
    squares = 0
        

    for line in map_lines:
        vectors.append([])
        for index, char in enumerate(line):
            if char == "#":
                vectors[line_counter-1].append(index)
        line_counter += 1
        
    #print(vectors)

    #looping over all vectors
    for n in range(len(vectors)):
        if len(vectors[n]) >= 2:
            v1 = vectors[n]
            for p in range(len(v1)):
                if p <= len(v1)-2:
                    i = p+1
                    while i < len(v1):
                        difference = n +(v1[i] - v1[p])
                        #check if differences is less then the vector of lists.
                        if (difference < len(vectors)) and(v1[i] in vectors[difference]) and (v1[p] in vectors[difference]):
                            squares += 1
                     
                        i += 1
    print(squares)

find_square_units()
