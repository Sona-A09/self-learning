def gcd(num1,num2):
    
    gcd=0
    
    smallest=num1 if num1<num2 else num2
    
    for i in range(1,smallest+1):
        
        if num1%i==0 and num2%i==0:
            
            gcd=i
            
    print(gcd)
    
gcd(10,5)
gcd(25,50)
gcd(9,15)
gcd(13,9)