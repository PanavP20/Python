total_chores=4
original_count=total_chores
print("How many chores are on todays list?",total_chores)
completed_count=0
chore_num=1
Sweater=""
T_shirt=""
Long_sleeve=""
Gloves=""
while chore_num  <=  total_chores:
    if chore_num == 1: next_chore = "Wash the Sweater"
    elif chore_num == 2: next_chore = "Wash the T-shirt"
    elif chore_num == 3: next_chore = "Wash the Long_sleeves"
    else:next_chore="Wash the Gloves"
    answer = input(f"Have you finished {next_chore}? yes/no:")
    if answer == "yes":
        completed_count += 1
        chore_num += 1
        print("Great Job- Chore completed")
    else:
        chore_num+=1
        print("Please finish it or check again")
    print("Chores remaining:",total_chores-completed_count)
    print()
print("Now lets safely peek at a infinite loop ...")
test_value=0
saftey_counter= 0
while test_value <= 0:
    print("This loop would never change so it will go forever!")
    saftey_counter+=1
    if saftey_counter == 3 :
        print("(Stopping here on purpose a real infinite loop would go n forever)")
        break
