momo_price=150
momo_quantity=4
pizza_price=400
pizza_quantity=2
coke_price=80
coke_quantity=3
momo_total=momo_price*momo_quantity
pizza_total=pizza_price*pizza_quantity
coke_total=coke_price*coke_quantity
subtotal=momo_total+pizza_total+coke_total
discount_eligible=subtotal>1000
discount=(subtotal*10)/100
discount= discount*discount_eligible
after_discount=subtotal-discount
vat=(after_discount*13)/100
final_bill=after_discount+vat
per_person=final_bill/3
print("momo total:",momo_total)
print("pizaa total:",pizza_total)
print("coke total:",coke_total)
print("subtotal:",subtotal)
print("discount:",discount)
print("amount after discount:",after_discount)
print("vat:",vat)
print("final bill:",final_bill)
print("each person pays:"per_person)

