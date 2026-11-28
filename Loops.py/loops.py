# loops
# used to repeat instructions
# while loops
#count=1
#while count <=5:
    #print ("Hello World",count)
    #count+=1

#i=5
#while i>=1:
    #print("afridi",i)
   # i-=1

#  Question :print the multiplication table of a number n

#i=1
#n=3
#while i<=10:
    #print(n*i)
   # i+=1


  #  q 4

#nums=[1,4,9,16,25,36,49,64,81,100]
#idx=0
#while idx<len(nums):
   # print(nums[idx])
   # idx+=1

    
#nums=(1,4,9,16,25,36,49,64,81,100)
#i=0
#x=36
#while i<len(nums):
    #if(nums[i]==x):
    #   print("Found at idx",i)
     #  break
   # else:
     # print("finding")

   # i+=1

# for loop (sequential traversal (list , string ,tuples))

#nums=[1,2,3,4,5]
#for val in nums:
  # print(val)
 

#nums=(1,2,3,4,56,7,8,9,3)
#x=3
#idx=0
#for el in nums:
   # if(el==x):
    #    print("number found at idx",idx)
   # idx+=1


# RANGE
    # return sequence of numbers
#seq= range(10)
#for i in seq:#(start,stop,step)
  #  print(i)

    # print even
#for i in range(2,100,2):
   #  print(i)
    # print odd
#for i in range(1,100,2):
   #  print(i)

         # print numbers from 100 to 1
#for i in range(100,0,-1):
    # print(i)

     # multilication table
#n=int(input("enter number :"))
#for i in range(1,11):
   #  print(n*i)

     # PASS STATEMENT (null statement) after some we write in this block
#for i in range(10):
   # pass
   # print ("some useful work")
     
# QUESTION: Sum in range
#n=6
#sum=0
#for i in range(1, n+1):
   # sum+=i
   # print(sum)

    # factorial
#n=5
#fact=1
#i=1
#while i<=n:
   # fact*=i
    #i+=1
    
#print("factorial=", fact)


    # for loop factorial
n=5
fact=1
    
for i in range(1,n+1):
 fact*=i
        
 print("factprial=",fact) 