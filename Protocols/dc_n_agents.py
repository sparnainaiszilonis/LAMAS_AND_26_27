import secrets
from functools import reduce
from operator import xor

#THE BASIC DC PROTOCOL FOR N AGENTS

#For now, these are hardcoded will have to change these later
nr_of_agents = 10
messages = {
    0:0,
    1:0,
    2:0,
    3:0,
    4:0,
    5:0,
    6:0,
    7:0,
    8:0,
    9:0
}



adjacency_list = {}
#the agents are all connected in a ring my undirected edges, so adjacency list looks like this:
#adjacency_list = {
# 1:[0, 2],
# 2:[1, 3] ...
# }

for x in range(nr_of_agents):
    if x == nr_of_agents - 1:
        adjacency_list[x] = [x - 1, 0]
    elif x == 0:
        adjacency_list[x] = [nr_of_agents - 1, x + 1]
    else:
        adjacency_list[x] = [x - 1, x + 1]

#memory = {
# (its own random pairs with the numbers tuple), (the XOR results of all the other agents)
# example:
# 1:((0,0),[1,0,1,1,0,0,0,0,1,0])
# }
memory = {}
last_random = 0
#A loop to generate random numbers between each agent
for x in range(nr_of_agents):
    if x == 0:
        last_random = secrets.randbits(1)
        memory[x] = ((last_random, secrets.randbits(1)), [])
    elif x == nr_of_agents - 1:
        previous_random = memory[x - 1][0][1]
        memory[x] = ((previous_random, last_random), [])
    else:
        previous_random = memory[x - 1][0][1]
        memory[x] = ((previous_random, secrets.randbits(1)), [])

#A loop to XOR the randomly generated numbers and share them with everyone
for x in range(nr_of_agents):
    xor_result = memory[x][0][0] ^ memory[x][0][1]
    if messages[x] == 1:
        xor_result = xor_result ^ messages[x]

    for y in range(nr_of_agents):
        memory[y][1].append(xor_result)

#A loop where every agent XORs the received values and finds out the result
results = {}
for x in range(nr_of_agents):
    result = reduce(xor, memory[x][1], 0)
    results[x] = result
    print(result)
