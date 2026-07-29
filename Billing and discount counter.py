#Billing and discount counter
custom=(input('Are you a member?'))
if custom=='yes':
    category=(input('Enter the category of the item:'))
    
    print('You are eligible for member discount!')
    
    if category=='Vegetables' or category=='vegetables':
        p1=float(input('Enter price:'))
        d1=p1*0.05
        f_bill=p1-d1
        print('Your new total is',f_bill)
        
    elif category=='Beverages' or category=='beverages':
        p2=float(input('Enter price:'))
        d2=p2*0.10
        f_bill=p2-d2
        print('Your new total is',f_bill)
        
    elif category=='Dairy' or category=='dairy':
        p3=float(input('Enter price:'))
        d3=p3*0.13
        f_bill=p3-d3
        print('Your new total is',f_bill)
        
    elif category=='Clothing' or category=='clothing':
        p4=float(input('Enter price:'))
        d4=p4*0.20
        f_bill=p4-d4
        print('Your new total is',f_bill)
        
    elif category=='Accessories' or category=='accessories':
        p5=float(input('Enter price:'))
        d5=p5*0.30
        f_bill=p5-d5
        print('Your new total is',f_bill)
        
    elif category=='Packed food' or category=='packed food':
        p6=float(input('Enter price:'))
        d6=p6*0.17
        f_bill=p6-d6
        print('Your new total is',f_bill)
        
    elif category=='Grooming' or category=='grooming':
        p7=float(input('Enter price:'))
        d7=p7*0.15
        f_bill=p7-d7
        print('Your new total is',f_bill)
        
    else:
        print('Enter a valid category')
else:
    price=float(input('Enter price:'))
    print('Sorry...you are not eligible for member discounts','\nYour total bill is',price)

    
