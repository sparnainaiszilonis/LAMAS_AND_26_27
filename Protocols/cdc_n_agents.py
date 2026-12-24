from dc_n_agents import dc_protocol

#THE round-based CDC PROTOCOL FOR N AGENTS

def initialize_cdc_memory(n, msg, slots):
    cdc_memory = {}
    for i in range(n):
        cdc_memory[i] = {
            "message": msg[i],
            "desired_slot": slots[i],
            "reserved_slots": {},
            "results": {},
            "rcvd0": False,
            "rcvd1": False,
            "dlvrd": False,
            "rcvd0_strong": False,
            "rcvd1_strong": False,
            "dlvrd_strong": False,
        }
    return cdc_memory

def slot_to_message(n, slots, round_nr):
    msg = {}
    for i in range(n):
        if slots[i] == round_nr:
            msg[i] = 1
        else:
            msg[i] = 0
    return msg

def message_to_message_per_slot(n, round_nr, cdc_memory):
    msg = {}
    for i in range(n):
        if cdc_memory[i]["desired_slot"] == round_nr and cdc_memory[i]["reserved_slots"][round_nr] == 1:
            msg[i] = cdc_memory[i]["message"]
        else:
            msg[i] = 0
    return msg

#Phase 1 of the CDC protocol
def slot_reservation(n, slots, cdc_memory):
    for i in range(1, n + 1):
        msg = slot_to_message(n, slots, i)
        dc_memory = dc_protocol(n, msg)
        for y in range(n):
            cdc_memory[y]["reserved_slots"][i] = dc_memory[y]["result"]

#Phase 2 of the CDC protocol
def msg_transmission(n, cdc_memory):
    for i in range(1, n + 1):
        dc_memory = dc_protocol(n, message_to_message_per_slot(n, i, cdc_memory))
        for y in range(n):
            cdc_memory[y]["results"][i] = dc_memory[y]["result"]

def weak_reception(n, cdc_memory):
    for i in range(n):
        rcvd1_final = False
        rcvd0_final = False
        if cdc_memory[i]["desired_slot"] != 0 and cdc_memory[i]["message"] == 1:
            rcvd1_final = True
        if cdc_memory[i]["desired_slot"] != 0 and cdc_memory[i]["message"] == 0:
            rcvd0_final = True
        for y in range(1, n + 1):
            if cdc_memory[i]["reserved_slots"][y] == 1 and cdc_memory[i]["results"][y] == 1:
                rcvd1_final = True
            if cdc_memory[i]["reserved_slots"][y] == 1 and  cdc_memory[i]["results"][y] == 0:
                rcvd0_final = True
        cdc_memory[i]["rcvd1"] = rcvd1_final
        cdc_memory[i]["rcvd0"] = rcvd0_final

def weak_delivery(n, cdc_memory):
    for i in range(n):
        if cdc_memory[i]["desired_slot"] != 0:
            dlvrd_final = False
            for y in range(1, n + 1):
                if  cdc_memory[i]["reserved_slots"][y] == 1 and cdc_memory[i]["message"] == cdc_memory[i]["results"][y]:
                    dlvrd_final = True
            cdc_memory[i]["dlvrd"] = dlvrd_final

def strong_reception(n, cdc_memory):
    for i in range(n):
        rcvd1_strong_final = False
        rcvd0_strong_final = False
        for y in range(1, n + 1):
            if cdc_memory[i]["desired_slot"] != y and cdc_memory[i]["reserved_slots"][y] == 1:
                if cdc_memory[i]["results"][y] == 1:
                    rcvd1_strong_final = True
                if cdc_memory[i]["results"][y] == 0:
                    rcvd0_strong_final = True
            if cdc_memory[i]["desired_slot"] == y and cdc_memory[i]["reserved_slots"][y] == 1:
                if cdc_memory[i]["results"][y] != cdc_memory[i]["message"]:
                    rcvd1_strong_final = True
                    rcvd0_strong_final = True
        cdc_memory[i]["rcvd1_strong"] = rcvd1_strong_final
        cdc_memory[i]["rcvd0_strong"] = rcvd0_strong_final

def strong_delivery(n, cdc_memory):
    for i in range(n):
        zero_slots = 0
        dlvrd_strong_final = 0
        if cdc_memory[i]["desired_slot"] != 0:
            for y in range(1, n + 1):
                if cdc_memory[i]["reserved_slots"][y] == 0:
                    zero_slots = zero_slots + 1
                if cdc_memory[i]["reserved_slots"][y] == 1:
                    if cdc_memory[i]["message"] == cdc_memory[i]["results"][y]:
                        dlvrd_strong_final = dlvrd_strong_final + 1
        if cdc_memory[i]["desired_slot"] != 0 and zero_slots <= 1:
            cdc_memory[i]["dlvrd_strong"] = True
        elif dlvrd_strong_final >= 2:
            cdc_memory[i]["dlvrd_strong"] = True
        else:
            cdc_memory[i]["dlvrd_strong"] = False



def cdc_protocol(n, msg, slots):
    cdc_memory = initialize_cdc_memory(n, msg, slots)
    slot_reservation(n, slots, cdc_memory)
    msg_transmission(n, cdc_memory)
    weak_reception(n, cdc_memory)
    weak_delivery(n, cdc_memory)
    strong_reception(n, cdc_memory)
    strong_delivery(n, cdc_memory)
    return cdc_memory

#def main():
#    # For now, these are hardcoded will have to change these later
#    nr_of_agents = 10
#    messages = {
#        0: 0,
#        1: 0,
#        2: 0,
#        3: 0,
#        4: 0,
#        5: 0,
#        6: 0,
#        7: 0,
#        8: 0,
#        9: 0
#    }
#
#    # Agent i wants slot j in i:j
#    desired_slots = {
#        0: 10,
#        1: 1,
#        2: 3,
#        3: 2,
#        4: 9,
#        5: 8,
#        6: 4,
#        7: 7,
#        8: 5,
#        9: 6
#    }
#
#    cdc_memory = cdc_protocol(nr_of_agents, messages, desired_slots)


#if __name__ == "__main__":
#    main()
