 from datetime import datetime, time

SIDES = ["Left", "Right"]
SLOTS_PER_SIDE = 10

def parse_time(tstr):
    s = tstr.strip()
    if "." in s and ":" not in s:
        s = s.replace(".", ":")
    try:
        return datetime.strptime(s, "%H:%M").time()
    except ValueError:
        raise ValueError("Time must be in HH:MM format (24-hour). Examples: 09:00 or 22:30 or 22.30")

def times_overlap(start1, end1, start2, end2):
    return (start1 < end2) and (start2 < end1)

def slot_id(side, number):
    return f"{side}-{number}"

# Initialize bookings: slot_id -> list of bookings
# Each booking is {"start": time, "end": time, "vehicle": str}
bookings = {slot_id(side, i + 1): [] for side in SIDES for i in range(SLOTS_PER_SIDE)}

def available_slots(start_t, end_t):
    free = []
    for sid, blist in bookings.items():
        conflict = any(times_overlap(b["start"], b["end"], start_t, end_t) for b in blist)
        if not conflict:
            free.append(sid)
    return free

def book_slot(slot, start_t, end_t, vehicle_id):
    if slot not in bookings:
        return False, "Invalid slot."
    if not (start_t < end_t):
        return False, "Start time must be before end time."
    for b in bookings[slot]:
        if times_overlap(b["start"], b["end"], start_t, end_t):
            return False, f"Slot {slot} is already booked from {b['start'].strftime('%H:%M')} to {b['end'].strftime('%H:%M')}."
    bookings[slot].append({"start": start_t, "end": end_t, "vehicle": vehicle_id})
    bookings[slot].sort(key=lambda x: x["start"])
    return True, f"Booked {slot} for {vehicle_id} from {start_t.strftime('%H:%M')} to {end_t.strftime('%H:%M')}."

def cancel_booking(slot, start_t, vehicle_id):
    if slot not in bookings:
        return False, "Invalid slot."
    for b in bookings[slot]:
        if b["start"] == start_t and b["vehicle"] == vehicle_id:
            bookings[slot].remove(b)
            return True, "Booking cancelled."
    return False, "No matching booking found."

def show_all_bookings():
    for sid in sorted(bookings.keys()):
        blist = bookings[sid]
        if blist:
            for b in blist:
                print(f"{sid}: {b['vehicle']} {b['start'].strftime('%H:%M')}-{b['end'].strftime('%H:%M')}")
        else:
            print(f"{sid}: free")

def input_time(prompt):
    while True:
        s = input(prompt).strip()
        try:
            return parse_time(s)
        except ValueError as e:
            print("Invalid time:", e)

def input_slot(prompt):
    while True:
        s = input(prompt).strip()
        if s in bookings:
            return s
        print("Invalid slot. Use format Left-1 .. Left-10 or Right-1 .. Right-10")

def main():
    print("Smart Parking — 20 slots (Left-1..Left-10, Right-1..Right-10)")
    # No example pre-booking here

    while True:
        print("\nOptions: 1) Check availability  2) Book slot  3) Cancel booking  4) Show all  5) Exit")
        choice = input("Choose option: ").strip()
        if choice == "1":
            s = input_time("Start time (HH:MM): ")
            e = input_time("End time (HH:MM): ")
            free = available_slots(s, e)
            if free:
                print("Available slots for that time:")
                print(", ".join(free))
            else:
                print("No slots available for that time range.")
        elif choice == "2":
            slot = input_slot("Slot (e.g., Left-3): ")
            s = input_time("Start time (HH:MM): ")
            e = input_time("End time (HH:MM): ")
            vehicle = input("Vehicle ID / Plate: ").strip()
            ok, msg = book_slot(slot, s, e, vehicle)
            print(msg)
        elif choice == "3":
            slot = input_slot("Slot (e.g., Left-3): ")
            s = input_time("Start time (HH:MM) of booking to cancel: ")
            vehicle = input("Vehicle ID / Plate used in booking: ").strip()
            ok, msg = cancel_booking(slot, s, vehicle)
            print(msg)
        elif choice == "4":
            show_all_bookings()
        elif choice == "5":
            print("Exiting.")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
