bill=5000
is_member=True
discount=bill >=5000
print("eligible for the 10 discount:",discount)
free_delivery=bill>2000
print(free_delivery)
membership=is_member
print(is_member)
any_benefits=discount or free_delivery or membership
print(any_benefits)