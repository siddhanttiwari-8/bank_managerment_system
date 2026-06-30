
# Simple Bank Management System
import json, os
DB="bank_db.json"
def load():
    return json.load(open(DB)) if os.path.exists(DB) else {}
def save(db):
    json.dump(db, open(DB,"w"), indent=2)
db=load()
while True:
    print("\n1.Create Account\n2.Login\n3.Exit")
    c=input("Choice: ")
    if c=="1":
        acc=input("Account No: ")
        if acc in db:
            print("Exists"); continue
        name=input("Name: "); pin=input("PIN: ")
        db[acc]={"name":name,"pin":pin,"bal":0,"hist":[]}
        save(db); print("Created")
    elif c=="2":
        acc=input("Account No: "); pin=input("PIN: ")
        if acc not in db or db[acc]["pin"]!=pin:
            print("Invalid"); continue
        while True:
            print("\n1.Deposit\n2.Withdraw\n3.Balance\n4.History\n5.Logout")
            x=input("Choice: ")
            if x=="1":
                a=float(input("Amount: "))
                db[acc]["bal"]+=a; db[acc]["hist"].append(f"Deposit {a}"); save(db)
            elif x=="2":
                a=float(input("Amount: "))
                if a<=db[acc]["bal"]:
                    db[acc]["bal"]-=a; db[acc]["hist"].append(f"Withdraw {a}"); save(db)
                else: print("Insufficient balance")
            elif x=="3":
                print("Balance:",db[acc]["bal"])
            elif x=="4":
                print(*db[acc]["hist"], sep="\n")
            elif x=="5":
                break
    elif c=="3":
        break
