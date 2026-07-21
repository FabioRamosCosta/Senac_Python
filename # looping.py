# looping
total=0
'''
if __name__ == "__main__":
    
    for i in range(5):
        venda = float(input("R$"))
        total += venda
        print(total)
        

        # looping
total=0
'''
if __name__ == "__main__":
    
    for i in range(0, 10):
    #    venda = float(input("R$"))
     #   total += venda
        print(i)
        

if __name__ == "__main__":
    
    for i in range(20, 0, -1):
    #    venda = float(input("R$"))
     #   total += venda
        print(i)
print('\n')
if __name__ == "__main__":
    
    for i in range(0, 31, 2):
    #    venda = float(input("R$"))
     #   total += venda
        print(i)

print('\n')
if __name__ == "__main__":
    
    for i in range(1, 31, 2):
    #    venda = float(input("R$"))
     #   total += venda
        print(i)

#Exercício 6
total=0

'''
if __name__ == "__main__":
    
    for i in range(5):
        venda = float(input("R$"))
        total += venda
        print(total)

#Exercício 6 (media)
#total=0
#total=0



if __name__ == "__main__":
    total=0
    for i in range(5):
        venda = float(input("R$"))
        total += venda

        cont= i+1 

print(cont)
print(total/cont)


if __name__ == "__main__":
    total=0
    venda_old = 0 
    for i in range(5):
        venda = float(input("R$"))
        if venda_old > venda:
            venda = venda_old
        else:
            venda_old = venda
     
        total += venda
        cont= i+1 

print(cont)
if venda > venda_old:
    print(venda)
else:
    print(venda_old)

'''

        
'''
if __name__ == "__main__":
    total=0
    venda=1000000
    venda_old = venda  
    for i in range(5):
        venda = float(input("R$"))
        if venda_old < venda:
            venda = venda_old
        else:
            venda_old = venda
     
        total += venda
        cont= i+1 

print(cont)
if venda < venda_old:
    print(venda)
else:
    print(venda_old)

'''
import numpy as np

# 1. Convert from a standard Python list
#arr_1d = np.array([1, 2, 3, 4]) 
range_arr = np.arange(9) 
print(range_arr)