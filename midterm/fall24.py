# question 8
def E(x1, x2, x3, x4):
    ...
def minimize_energy(epsilon: float):
    output = []

    # find minimum first
    min = E(-1,-1,-1,-1)
    foundMin = False
    for i in range(2):
        for x1 in [-1, 1]:
            for x2 in [-1, 1]:
                for x3 in [-1, 1]:
                    for x4 in [-1, 1]:
                        if not foundMin:
                            if E(x1,x2,x3,x4) < min:
                                min = E(x1,x2,x3,x4)
                        else:
                            if E(x1,x2,x3,x4) <= min + epsilon:
                                output.append([x1,x2,x3,x4])
        foundMin = True
    return output

# question 7 
def zeros(x: float):
    zeros = 0;
    while (int(x) == 0):
        zeros += 1
        x*=10
    return zeros -1


# q5

def favourite_candy(faves, c):
    output = 0
    for value in faves.values():
        if value == c:
            output +=1

    return output

# q6
def most_popular_candy(faves):
    pop = {}
    #assign values
    for candy in faves.values():
        try:
            pop[candy] += 1
        except:
            pop[candy] = 0

    max = [0, ""]
    # find most popular candy
    for candy in pop:
        if pop[candy] > max[0]:
            max[0] = pop[candy]
            max[1] = candy

    output = []
    # find all users
    for user in faves:
        if faves[user] == max[1]:
            output.append(user)

    return output


    

print(most_popular_candy({"Alice": "Mars", "Bob": "Snickers", "Charlie": "Mars", "Dave": "Coffee time"}, "Mars"))
