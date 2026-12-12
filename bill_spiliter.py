#mini project 2:Smart ill Splitter
total_bill=float(input("Enter Food bill: "))
vat_persent=float(input("Enter Food VAT percentage: "))
people=int(input("How many people split the bill ? : "))
vat_amount=(total_bill*vat_persent)/100
final_bill=total_bill+vat_amount
per_person=round(final_bill/people)

print("\n --- Restaurant Bill Receit ---")
print(f"Food bill:\t{total_bill},Taka")
print(f"Vat \t({vat_persent}%):\t{vat_amount} Taka")
print(f"total_Bill:\t{final_bill}Taka")
print(f"Each person:\t{per_person}Taka")