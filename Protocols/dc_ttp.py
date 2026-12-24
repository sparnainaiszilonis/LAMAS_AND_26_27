from functools import reduce
from operator import xor

#THE DC PROTOCOL FOR N AGENTS WITH A TRUSTED THIRD PARTY

def initialize_dc_ttp_memory(n, msg):
    dc_ttp_memory = {}
    for i in range(n):
        dc_ttp_memory[i] = {
            "message": msg[i],
            "result": 0
        }
    return dc_ttp_memory

def initialize_ttp_memory():
    ttp_memory = []
    return ttp_memory

def message_to_ttp(n, ttp_memory, dc_ttp_memory):
    for i in range(n):
        ttp_memory.append(dc_ttp_memory[i]["message"])

def ttp_xor(ttp_memory):
    return reduce(xor, ttp_memory, 0)

def results_to_agents(n, result, dc_ttp_memory):
    for i in range(n):
        dc_ttp_memory[i]["result"] = result

def ttp_protocol(n, msg):
    dc_ttp_memory = initialize_dc_ttp_memory(n, msg)
    ttp_memory = initialize_ttp_memory()
    message_to_ttp(n, ttp_memory, dc_ttp_memory)
    results_to_agents(n, ttp_xor(ttp_memory), dc_ttp_memory)
    return dc_ttp_memory

def main():
    # These are hardcoded for now, must change later
    nr_of_agents = 10
    messages = {
        0: 0,
        1: 0,
        2: 0,
        3: 0,
        4: 0,
        5: 0,
        6: 0,
        7: 0,
        8: 0,
        9: 0
    }
    dc_ttp_memory = ttp_protocol(nr_of_agents, messages)



if __name__ == "__main__":
    main()