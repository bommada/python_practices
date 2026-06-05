cart_amount = float(input('Please enter total cart amount:'))

if cart_amount<500:
    print('Delivery Charges Applicable')
    print('Coupon of 50 INR applied')
elif cart_amount<1000:
    print('Delivery Charges Applicable')
    print('Coupon of 100 INR applied')
elif cart_amount<2000:
    print('Delivery is Free')
    print('Discount of 5% applicable')
else:
    print('Delivery is Free')
    print('Discount of 10% applicable')
    

    
