# ============================= ATM Apprentice Helper ==============================
print("============================= ATM Apprentice Helper ==============================")
print()
print ("HIIIII! I am the Cashier's apprentice Euphoria. I have built a ATM for you.. take you cash HERE!! ")

tot_100 = tot50 = tot20 = tot10 = tot5 = tot1 = 0

Cs= 0
Td= 0

Serve_P = True

while Serve_P:
    Name= input("What is your name: ")
    amount= int(input(f"Hi {Name}! How much money do you want from ATM: "))
    if amount <= 0:
        print("NOOOOO! YOU ARE DOING EVERYTHING WRONG! POSITVE INTEGERS only!")
        continue
    else:
        print(f"DISPENSING {amount} UNITS FOR {Name}")
        RemainA = amount
        idx = 1
        while idx <= 6:
            if idx == 1:
                value = 100
            elif idx == 2:
                value = 50
            elif idx == 3:
                value = 20
            elif idx == 4:
                value = 10
            elif idx == 5:
                value = 5
            elif idx == 6:
                value = 1
            else:
                print("NOO0, YOU NINCOMPOOP! IT HAS TO BE 6 OR LESS REMEMBER?!")
            count= RemainA // value
            if count > 0:
                print(f"{count} x {value} = {count*value} " )
                RemainA -= count*value
                if value == 100:
                    tot_100 += count
                elif value == 50:
                    tot_50 += count
                elif value == 20:
                    tot_20 += count
                elif value == 10:
                    tot_10 += count
                elif value == 5:
                    tot5 += count
                elif value == 1:
                    tot1 += count
                else:
                    print("I TOLD YOU!! NINCOMPOOP! HMMPH")
            idx += 1
        Cs += 1
        Td += amount
        print(f"TRANSACTION COMPLETED FOR {Name}. IN A ROBOTIC VOICE PLEASE")
        Repeat = input("Next customer (yes/no)")
        if Repeat == "no":
            Serve_P= False
print()
print("="*35)
print()

print("Daily Denomination Report")
for slot in range(1,7):
    if slot == 1:
        value= 100
        total= tot_100
    elif slot == 2:
        value= 50
        total= tot_50
    elif slot == 3:
        total= tot_20
        value = 20
    elif slot == 4:
        value= 10
        total= tot_10
    elif slot == 5:
        value= 5
        total= tot5
    elif slot == 6:
        value= 1
        total= tot1
    else:
        print("FOR THE MILLIONTH TIME, YOU NICOMPOOP")
    if total > 0:
        print(f"if {value } unit notes despensed {total}")
        for note in range(total):
            print("=", end = "")

print("BYE")