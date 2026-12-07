total=0
failed=0
for count in range(1, 7):
    curr_marks: float=float(input(f"enter mark{count}:"))
    total+=curr_marks
    if curr_marks<50:
        failed+=1
average: float =total/5
if average>=60 and failed==0:
    print("excellent performance.")
elif average >=50:
    print("pass")
else:
    print("fail")
