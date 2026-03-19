import pickle

with open("employee.dat", "wb") as fh:
    dict1 = dict()
    opt = "Y"
    while opt.upper() == "Y":
        EMPNo = int(input("Enter employee number:"))
        Name = input("Enter employee name:")
        Age = int(input("Enter age:"))
        Salary = int(input("Enter salary:"))
        dict1["EMPNo"] = EMPNo
        dict1["Name"] = Name
        dict1["Age"] = Age
        dict1["Salary"] = Salary
        pickle.dump(dict1, fh)
        opt = input("Do you want to enter another entry? Y/N:")
