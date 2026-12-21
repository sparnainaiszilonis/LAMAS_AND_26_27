from functools import reduce
from operator import xor

#THE DC PROTOCOL FOR N AGENTS WITH A TRUSTED THIRD PARTY

#These are hardcoded for now, must change later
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

ttp_memory = []

#Each agent sends its message to the trusted third party
for x in range(nr_of_agents):
    ttp_memory.append(messages[x])

#The trusted third party XORs the messages
ttp_result = reduce(xor, ttp_memory, 0)

#The trusted third party sends the result back to all agents
results = {}
for x in range(nr_of_agents):
    results[x] = ttp_result
    print(results[x])
