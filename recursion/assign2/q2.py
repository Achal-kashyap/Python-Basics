def total(n):                
    if n == 0:                            
        return 0                             
    return n + total(n - 1)


# if n == 0:                            
#     return 0       this is base case in this code when function calls itself again and again and at n=0 it stops 
# the further repeation.
