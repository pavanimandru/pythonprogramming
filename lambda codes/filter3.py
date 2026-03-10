num=[12,15,7,18,20,21,25]
print(list(filter(lambda x: (x%3==0) ^ (x%5==0),num)))