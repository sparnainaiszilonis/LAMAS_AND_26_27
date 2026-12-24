from dc_ttp import ttp_protocol
from cdc_n_agents import message_to_message_per_slot, initialize_cdc_memory, slot_to_message, weak_reception, weak_delivery, strong_reception, strong_delivery

#Phase 1 of the CDC TTP protocol
def slot_reservation_cdc_ttp(n, slots, cdc_memory):
    for i in range(1, n + 1):
        msg = slot_to_message(n, slots, i)
        dc_ttp_memory = ttp_protocol(n, msg)
        for y in range(n):
            cdc_memory[y]["reserved_slots"][i] = dc_ttp_memory[y]["result"]

#Phase 2 of the CDC TTP protocol
def msg_transmission_cdc_ttp(n, cdc_memory):
    for i in range(1, n + 1):
        msg = message_to_message_per_slot(n, i, cdc_memory)
        dc_ttp_memory = ttp_protocol(n, msg)
        for y in range(n):
            cdc_memory[y]["results"][i] = dc_ttp_memory[y]["result"]

def cdc_ttp_protocol(n,msg, slots):
    cdc_memory = initialize_cdc_memory(n, msg, slots)
    slot_reservation_cdc_ttp(n, slots, cdc_memory)
    msg_transmission_cdc_ttp(n, cdc_memory)

    weak_reception(n, cdc_memory)
    weak_delivery(n, cdc_memory)
    strong_reception(n, cdc_memory)
    strong_delivery(n, cdc_memory)
    return cdc_memory
