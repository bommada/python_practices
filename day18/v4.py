cart_amount = float(input('Please enter total cart amount:'))

delivery_charge=0

if cart_amount>=1000:
    print('Your Delivery is Free')
    if cart_amount>=2000:
	    discount = ((cart_amount*10)/100)
	    cart_amount -= discount
    else:
	    discount = ((cart_amount*5)/100)
	    cart_amount -= discount
		
else:
    delivery_charge=50
    print('Delivery charges of INR',delivery_charge,'will be applied')
    if cart_amount>=500:
	    cart_amount -= 100
    else:
	    cart_amount -= 50
    
print('Your total bill amount is:',cart_amount+delivery_charge)
