#!/usr/bin/env python3
"""
Production Line Simulator - CLI Interface
"""
import os

from production_line import advance, render
import variables


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def do_run():
    advance()
    clear()
    render()


def do_show():
    clear()
    render()


def do_reset():
    variables.materials = 30
    variables.forming_queue = variables.forming_prod = 0
    variables.cnc_queue = variables.cnc_prod = 0
    variables.buffing_queue = variables.buffing_prod = 0
    variables.completed = 0
    variables.turn = 0
    clear()
    render()


def settings():
    while True:
        print("\n--- SETTINGS MENU ---")
        print("1) Adjust materials per turn")
        print("2) Adjust station min/max outputs")
        print("3) Back\n")

        choice = input("Select an option (1-3): ").strip().lower()
        if choice in ("3", "back"):
            break

        elif choice in ("1", "materials", "m"):
            inp = input(f"Enter new materials per turn (current: {variables.materials}): ").strip().lower()
            try:
                val = int(inp)
                if val > 0:
                    variables.materials = val
                    print(f"Materials per turn set to {variables.materials}.")
                else:
                    print("Please enter a positive integer.")
            except ValueError:
                print("Invalid input.")

        elif choice in ("2", "station", "s"):
            print("\nChoose station to adjust:")
            print("1) Forming")
            print("2) CNC")
            print("3) Buffing")
            print("4) Back\n")

            station_choice = input("Select a station (1-4): ").strip().lower()
            if station_choice in ("4", "back"):
                continue

            if station_choice == "1":
                station_name = "Forming"
                cur_min, cur_max = variables.forming_min, variables.forming_max
            elif station_choice == "2":
                station_name = "CNC"
                cur_min, cur_max = variables.cnc_min, variables.cnc_max
            elif station_choice == "3":
                station_name = "Buffing"
                cur_min, cur_max = variables.buffing_min, variables.buffing_max
            else:
                print("Invalid choice.")
                continue

            print(f"\nAdjusting {station_name} (current min/max: {cur_min}/{cur_max})")
            try:
                new_min = int(input(f"Enter new MIN for {station_name}: ").strip())
                new_max = int(input(f"Enter new MAX for {station_name}: ").strip())
                if new_min > 0 and new_max >= new_min:
                    if station_choice == "1":
                        variables.forming_min = new_min
                        variables.forming_max = new_max
                    elif station_choice == "2":
                        variables.cnc_min = new_min
                        variables.cnc_max = new_max
                    elif station_choice == "3":
                        variables.buffing_min = new_min
                        variables.buffing_max = new_max
                    print(f"{station_name} range set to {new_min}-{new_max}.")
                else:
                    print("Invalid range. MAX must be >= MIN and both > 0.")
            except ValueError:
                print("Invalid input. Please enter integers.")
        else:
            print("Invalid choice. Try again.")


def parse_cmd(s: str):
    parts = s.strip().split()
    if not parts:
        return ("noop", None)
    cmd = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else None
    return (cmd, arg)


def main():
    do_show()
    while True:
        raw = input("\nPress Enter or type [run (r) | show (s) | reset (rs) | quit (q) | settings (st)]: ").strip().lower()

        if raw in ("", "run", "r"):
            do_run()
        elif raw in ("show", "s"):
            do_show()
        elif raw in ("reset", "rs"):
            do_reset()
        elif raw in ("quit", "exit", "q"):
            break
        elif raw in ("settings", "st"):
            settings()
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
