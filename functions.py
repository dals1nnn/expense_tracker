import argparse #add(with description and ammount), update, delete, view, summary, summary of especificy mounth
import json #to read json ofc
from datetime import date #to get date ofc

#arfparse functions
def command():
    parser = argparse.ArgumentParser()
    subparser = parser.add_subparsers(dest="commands")

    subparser.add_parser("list", help="show the list of expenses")
    subparser.add_parser("summary", help="show the summary of expenses")

    add_parser = subparser.add_parser("add", help="EX: py main.py add --description ""Lunch"" --amount 20")
    add_parser.add_argument("--description")
    add_parser.add_argument("--amount", type=float)

    delete_parser = subparser.add_parser("del", help="delete an item.ex: py main.py del --index 1")
    delete_parser.add_argument("--index", type=int)    

    args = parser.parse_args()

    if args.commands == "list":
        data = getJson(".\\expenses.json")
        print("ID   Date            Description                   Amount")
        for tasks in data:
            #10 30
            print(f"{tasks["id"]:<5}{tasks["date"]:<16}{tasks["description"]:<30}{tasks["amount"]}")
            print("")
    elif args.commands == "summary":
        data = getJson(".\\expenses.json")
        summary = 0.00
        for tasks in data:
            summary = float  (tasks["amount"]) + summary
        print(f"The total ammount is {summary}")
    elif args.commands == "add":
        addExpense(".\\expenses.json", args.description, args.amount)
        print("New item added")
    elif args.commands == "del":
        deleteExpense(".\\expenses.json", args.index)
        refreshIndex(".\\expenses.json")
        print(f"Item {args.index} deleted!")





def getcurrentDate():
    date_string = date.today().strftime("%Y-%m-%d")
    return date_string

# json functions
def getJson(url):
    with open(url, "r") as file:
        data = json.load(file)
    return data
    
def addExpense(jsonData, desc, amount):
    time = getcurrentDate()
    with open(jsonData, "r") as file:
        data = json.load(file)
    newElement = {
        "id": (len(data) + 1),
        "date": time,
        "description": desc,
        "amount": amount
    }
    data.append(newElement)
    with open(jsonData, "w") as file:
        json.dump(data, file, indent=4)
    
def deleteExpense(jsonData, index):
    with open(jsonData, "r") as file:
        data = json.load(file)
    del data[(index - 1)]
    with open(jsonData, "w") as file:
        json.dump(data, file, indent=4)


def refreshIndex(jsonData):
    with open(jsonData, "r") as file:
        data = json.load(file)
    count = 1
    for index in data:
        index["id"] = count
        count = count + 1
    with open(jsonData, "w") as file:
        json.dump(data, file, indent=4)