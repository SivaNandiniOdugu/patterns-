
'''rows=int(input("enter no of rows:"))

symbol=input("enter any symbol:")


#Increasing Tringle
for i in range(rows):
    for j in range(i):
         print(symbol,end=" ")
         
    print()




print()
print()

#Decreasing Tringle
for i in reversed(range(rows)):
    for j in range(i):
         print(symbol,end=" ")
         
    print()

print()
print()

#Hill
k=1
for i in (range(1,rows+1)):
    for j in range(1,k+1):
         print(symbol,end=" ")
    k=k+2
    print()


print()
print()

# reversed Hill
k=6
for i in range(1,rows+1):
     for j in range(1,k):
          print(symbol,end=" ")
     k=k-2
     print()



#reversed pyramid
k=10
for i in range(1,rows+1):
     for j in range(1,i):
         print(" ",end=" ") 
     for j in range(1,k):
          print(symbol,end=" ")
     k=k-2
     print()


#pyramid
for i in range(0,rows):
    for j in range(0,rows-i-1):
        print(" ",end="")
    for j in range(0,2*i+1):
        print(symbol,end="")
  
    print()


    





    
k=10
for i in range(1,rows+1):
     for j in range(1,i):
         print(" ",end=" ") 
     for j in range(1,k):
          print(symbol,end=" ")
     k=k-2
     print()

#reversed pyramid

for i in range(0,rows):
     for j in range(0,i):
         print(" ",end=" ") 
     for j in range(0,2*rows-2*i-1):
          print(symbol,end=" ")
     
     print()


#Hallow pyramid
def pyramid(rows,symbol='*'):
 for i in range(0,rows):
     print(' ' * (rows-i-1),end='')
     if i==0:
      print(symbol)
      continue


     if i==rows-1:
      print(symbol*(2*i+1))
      continue

     innerspaces=2*i-1
     print(symbol+innerspaces*' '+symbol,end="")


pyramid(4,'*')



def hollow_pyramid(rows, symbol='*'):
    for i in range(rows):
        # left padding
        print(' ' * (rows - i - 1), end='')

        # first row (top)
        if i == 0:
            print(symbol)
            continue

        # bottom row (full)
        if i == rows - 1:
            print(symbol * (2 * i + 1))
            continue

        # middle rows: symbol, inner spaces, symbol
        inner_spaces = 2 * i - 1
        print(symbol + ' ' * inner_spaces + symbol)

# example
hollow_pyramid(6, '*')




#Hallow pyramid
def pyramid(rows,symbol='*'):
  for i in range(rows):
     print(' ' * (rows-i-1),end='')

     if i==0:
      print(symbol)
      continue


     if i==rows-1:
      print(symbol*(2*i+1))
      continue

     innerspaces=2*i-1
     print(symbol+' '*innerspaces+symbol)


pyramid(4,'*')














     
def U(rows,symbol):
   for i in range(rows):
      if(i<rows-1):
         print(symbol+ (rows-2)*' '+symbol)
         continue
      if(i==rows-1):
         print((rows-3)*' '+ symbol)

   return 'U'




'''




import math
def J(rows,symbol='* '):
  for i in range(1,rows+1):
        space=math.floor(rows+1/2)
        if i==1:
           print(symbol*(rows))
           continue
        if(i==rows-1):
           print(symbol+ '   ' +symbol)
           continue
        if(i==rows):
          print(symbol* (rows-2))
          continue

        else:
            print(space*' '+symbol)

  return 'J'


   




def A(rows,symbol='* '):
    for i in range(1,rows+1):
      innerspace=rows-1
      if(i==1):
        print( ' '+symbol*(rows-2))
        continue

      if i==(math.floor(rows/2)+1):
        print(symbol*(rows-1))
        continue
      
      else:
        print(symbol+innerspace*' '+symbol) 
        continue
    return "A"









 

 
def S(rows,symbol='*'):
    for i in range(rows+1):
        if (i==1 or i==rows-2 or i==rows):
         print( ' '+symbol*(rows-2))
         continue

        if(i==rows-1):
           print('  '*(i-1) +symbol)
           continue

        if(i==2):
           print(symbol)
           continue
    return 'S'
   

  
def T(rows,symbol='*'):
    for i in range(1,rows+1):
        if i==1:
            print(symbol*(rows))
            continue
        else:
          print('  '*(int(rows/2))+symbol)
          continue

    return 'T'

def H(rows,symbol='*'):
    for i in range(1,rows+1):
      innerspace=rows-1

      if i==(math.floor(rows/2)+1):
        print(symbol*(rows-1))
        continue
      
      else:
        print(symbol+innerspace*' '+symbol) 
        continue

    return 'H'


def E(rows,symbol='*'):
    for i in range(1,rows+1):
      

      if (i==1  or   i==(math.floor(rows/2)+1) or i==rows):
        print(symbol*(rows-1))
        continue
      
      else:
        print(symbol) 
        continue

    return 'E'



print(E(5,'$ '))



def W(rows,symbol='*'):
    for i in range(1,rows+1):
      innerspace=rows-1

      if i==(rows-1):
        print(symbol*(rows-1))
        continue
      
      if i==(math.floor(rows/2)+1):
        print(symbol+' '+symbol+' '+symbol)
        continue
      
      else:
        print(symbol+innerspace*' '+symbol) 
        continue

    return 'W'

def N(rows,symbol='*'):
  for i in range(rows):
    for j in range(rows):
        if j==0:
           print(symbol ,end='')
        elif j==rows-1:
           print(symbol ,end='')
        elif j==i:
           print(symbol ,end='')
        else:
           print('  ',end='')

    print()
 
  return "N"


'''
J(5,'$ ') 
print()
A(5,'$ ')
print()
S(5,'$ ')
print()
H(5,'$ ')
print()
W(5,'$ ')
print()
A(5,'$ ')
print()
N(5,'$ ')
print()
T(5,'$ ')
print()
H(5,'$ ')
print()
A(5,'% ')
print()
N(5,'% ')
print()
N(5,'% ')
print()
A(5,'% ')
print()

'''












