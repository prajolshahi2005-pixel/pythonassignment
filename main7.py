students=52
capacity=3
full_benches=students//capacity
print(full_benches)
leftover=students%capacity
print(leftover)
additional_students=(capacity-leftover)%capacity
print(additional_students)