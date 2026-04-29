import itertools
from collections import defaultdict

capacities = {1: 10, 2: 20, 3: 20, 4: 30}
priorities = {1: 1, 3: 2, 2: 3, 4: 4}
all_buses = {1, 2, 3, 4}

data = defaultdict(dict)

for i in range(7):
    print(f"Day {i+1}")
    data[i+1]["customers"] = int(input("Customer = "))
    data[i+1]["travel_days"] = int(input("Travel days = "))



occupied_buses = [set() for _ in range(7)]

for day in range(7):
    available_bus = {bus for bus in all_buses if bus not in occupied_buses[day]}

    bestPrio = (99,99)
    buses = ()
    for i in range(1,len(available_bus)+1):
        for combination in itertools.combinations(available_bus,i):
            cap = 0
            busesPrio = set()
            CurPrio = ()
            for bus in combination:
                cap += capacities[bus]
                busesPrio.add(priorities[bus])
            if cap >= data[day+1]["customers"]:
                CurPrio = (len(combination),tuple(sorted(busesPrio)))
                if CurPrio < bestPrio:
                    bestPrio = CurPrio
                    buses = combination
    if buses:
        print(f"Day [{day+1}] Bus =", *buses)
        for i in range(data[day+1]["travel_days"]):
            for bus in buses:
                if i+day <= 6:
                    occupied_buses[i+day].add(bus)
    else: print(f"Day [{day+1}] Bus = 0")