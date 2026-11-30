registrations = [
    {"event": "10K", "fee":80},
    {"event": "21K", "fee":120},
    {"event": "10K", "fee":80},
    {"event": "5K", "fee":70},
    {"event": "21K", "fee":120},
    {"event": "10K", "fee":80},
    {"event": "15K", "fee":90},
]

def fee_registration_value(registrations):
    counts= {}
    for r in registrations:
        fees = r["fee"]
        event = r["event"]

        if event in counts:
            counts[event]= counts[event]+fees
        else:
            counts[event]= fees
    return counts
print(fee_registration_value(registrations))