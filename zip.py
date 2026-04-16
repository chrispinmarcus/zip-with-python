names = ["Spongebob", "Patrick", "Squidward"]
ages = [30, 35, 50]
jobs = ["Cook","Unemployed", "Cashier"]

data = zip(names, ages, jobs)

for name, age , jobs in data:
    print(f"{name} is {age} years old {jobs}")
