note_100=0
note_50=0
note_50=0
note_20=0
note_10=0
note_1=0
customers_served=0
total_dispensed=0
Serving=True
while Serving:
    name=input("Insert customer name")
    amount=int(input(f"Hello {name}Please enter how much you want to dispense:"))
    if amount <= 0:
        print("Invalid amount please enter a positive number")
        print(f"\n Dispensing{amount} units for {name}:")
    remaining=amount
    idx=1
    while idx <= 6:
        if idx ==1: value = 100
        if idx ==2: value = 50
        if idx ==3: value = 20
        if idx ==4: value = 10
        if idx ==5: value = 5
        else:value=1
        count=remaining // value
        if count >0:
            print(f"{count} x {value}unit-notes= count*value")
            remaing-= count*value
            if value == 100:total_100+=100
            elif value == 50:total_50+=50
            elif value == 20:total_200+=20
            elif value == 10:total_10+=10
            elif value == 5:total_5+=5
            else: total_1 += count
        idx +=1
    customers_served+=1
    total_dispensed += count
    print(f"transaction complete,{name}!\n")
    again=input("Next customer?(yes/no):").strip().lower()
    if again != "yes":
        serving=False
for slot in range (1,7):
    if slot == 1:value,total=100,total_100
    if slot == 2:value,total=50,total_50
    if slot == 3:value,total=20,total_100
    if slot == 4:value,total=10,total_10
    if slot == 5:value,total=5,total_5