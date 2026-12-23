import secrets
from functools import reduce
from operator import xor

#THE BASIC DC PROTOCOL FOR N AGENTS

""""
This function positions all agents in a ring structure. It means that each agent has an edge with
two adjacent agents. Exactly two agents have an edge with any agent.
n is the number of agents
the function returns the adjacency list of the agents
"""
def create_ring_structure(n):
    adjacency_list = {}
    #the agents are all connected in a ring my undirected edges, so adjacency list looks like this:
    #adjacency_list = {
    # 1:[0, 2],
    # 2:[1, 3] ...
    # }

    for i in range(n):
        if i == n - 1:
            adjacency_list[i] = [i - 1, 0]
        elif i == 0:
            adjacency_list[i] = [n - 1, i + 1]
        else:
            adjacency_list[i] = [i - 1, i + 1]

    return adjacency_list

def initialize_memory(n, msg):
    memory = {}
    for i in range(n):
        memory[i] = {
            "message": msg[i],
            "random": {},
            "announcements": [],
            "result": 0
        }
    return memory

def generate_random_bits(n, memory, adjacency_list):
    for i in range(n):
        for j in adjacency_list[i]:
            if j not in memory[i]["random"]:
                new_bit = secrets.randbits(1)
                memory[i]["random"][j] = new_bit
                memory[j]["random"][i] = new_bit


def xor_random_share(n, memory):
    for i in range(n):
        xor_result = reduce(xor, memory[i]["random"].values(), memory[i]["message"])
        for j in range(n):
            memory[j]["announcements"].append(xor_result)


def xor_announcements(n, memory):
    for i in range(n):
        result = reduce(xor, memory[i]["announcements"], 0)
        memory[i]["result"] = result
        print(result)

def dc_protocol(n, messages):
    adjacency_list = create_ring_structure(n)
    memory = initialize_memory(n, messages)
    generate_random_bits(n, memory, adjacency_list)
    xor_random_share(n, memory)
    xor_announcements(n, memory)
    return memory

#def main():
#    # For now, these are hardcoded will have to change these later
#    nr_of_agents = 10
#    messages = {
#        0: 0,
#        1: 0,
#        2: 0,
#        3: 1,
#        4: 0,
#        5: 0,
#        6: 0,
#        7: 0,
#        8: 0,
#        9: 0
#    }
#    memory = dc_protocol(nr_of_agents, messages)

#if __name__ == "__main__":
#    main()
