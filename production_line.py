import random
from variables import materials, forming_queue, forming_prod
from variables import cnc_queue, cnc_prod
from variables import buffing_queue, buffing_prod
from variables import completed, turn
from variables import forming_min, forming_max
from variables import cnc_min, cnc_max
from variables import buffing_min, buffing_max

TICK_DEFAULT = 1

def advance():
    global materials, forming_queue, forming_prod
    global cnc_queue, cnc_prod
    global buffing_queue, buffing_prod
    global completed, turn

    #Materials supply
    incoming = materials
    forming_queue += incoming

    #Forming
    forming_prod = random.randint(forming_min, forming_max)
    forming_prod = min(forming_prod, forming_queue)
    forming_queue -= forming_prod
    cnc_queue += forming_prod

    #CNC
    cnc_prod = random.randint(cnc_min, cnc_max)
    cnc_prod = min(cnc_prod, cnc_queue)
    cnc_queue -= cnc_prod
    buffing_queue += cnc_prod

    #Buffing
    buffing_prod = random.randint(buffing_min, buffing_max)
    buffing_prod = min(buffing_prod, buffing_queue)
    buffing_queue -= buffing_prod
    completed += buffing_prod

    turn += 1

def make_box(title, queue, width=30, label="Queue"):
    top = "┌" + "─" * (width - 2) + "┐"
    inner = f"{label}: {queue}"
    stats = f"│{inner:^{width-2}}│"
    name  = f"│{title:^{width-2}}│"
    bottom = "└" + "─" * (width - 2) + "┘"
    return [top, stats, name, bottom]

def make_counter_box(title, value, width=30, label=None):
    label = label or title
    top = "┌" + "─" * (width - 2) + "┐"
    inner = f"{label}: {value}"
    stats = f"│{inner:^{width-2}}│"         
    name  = f"│{title:^{width-2}}│"
    bottom = "└" + "─" * (width - 2) + "┘"
    return [top, stats, name, bottom]


def render():
    forming_box = make_box("Forming", forming_queue , width=30)
    cnc_box = make_box("CNC", cnc_queue , width=30)
    buffing_box = make_box("Buffing", buffing_queue , width=30)
    completed_box = make_counter_box("Completed", completed, width=30)
                       
    print(f"\nTurn: {turn}\n")
    print(f"\nMin/Max:\n")
    print(f"Forming : {buffing_min}/{buffing_max}")
    print(f"CNC: {cnc_min}/{cnc_max}")
    print(f"Buffing: {buffing_min}/{buffing_max}\n")
    print(f"\nMaterials supplied per turn: {materials}\n")
    for lines in zip(forming_box, cnc_box, buffing_box, completed_box):
        print("  ->  ".join(lines))

