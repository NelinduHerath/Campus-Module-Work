

from datetime import date
st_name: str = input("Enter name: ")
st_address: str = input("Enter address: ")
st_birth_year: int = int(input("Enter birth year: "))

date_time_now: int = date.today().year

is_approved: bool = date_time_now - st_birth_year >= 18

with open("success.txt" if is_approved else "rejection.txt", "w") as file:
    file.write(f"Student name: {st_name}\n")
    file.write(f"Student address: {st_address}\n")
    file.write("Success" if is_approved else "Rejected\n")


