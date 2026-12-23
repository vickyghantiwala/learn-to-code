Entry = float(input("enter entry price:"))
sl_leval = float(input("enter sl price:"))
Qty = int(input("enter qty:"))
Risk = (Entry-sl_leval)*Qty
print ("my risk is Rs.",Risk)