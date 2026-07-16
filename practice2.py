#import array

#a = array.array("i",[2,5,3,8,10])

#print(a)




#from array import *

#a = array("i",[2,5,3,8,10])

#a.insert(3,19)
#print(a)


#from array import *

#from array import *
#a = array ("i",{2,5,8,10})

#print(a)
#print(type(a))
#a.reverse()
#print(a)


#from array import *

# 1. Create the empty integer array
#a = array("i", [])

# 2. Get the first number and immediately append it to the array
#first_num = int(input("enter number: "))
#a.append(first_num)

# 3. Loop to get the next two numbers
#for i in range(0, 2):
    # Notice the parentheses here: int(input(...))
    #a.append(int(input("enter the next number: ")))

# 4. Print all elements in the array
#for x in a:
    #print(x)

    #n= int(input("enter number of elements"))
    #arr=[]
    #for i in range(n):
        #arr.append(int(input("enter element:")))

#string function:

#text = "Hello"

#print(text.endswith("E"))      
#print(text.capitalize())     
#print(text.replace("e", "A"))   
#print(text.find("l"))          
#print(text.count("ll"))


# finding max num

def find_max(arr):
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

print(find_max ([ 3, 7, 2, 9, 1 ] ) )


# sum of array of elements
def sum_array(arr):
    total = 0
    for num in arr:
        total += num 
    return total
print(sum_array ([1,2,3,4,5]))

# Reverse an array
def reverse_array(arr):
    reversed_arr = []
    for i in range (len(arr) -1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr

print(reverse_array([1,2,3,4,5]))

#remove duplicates
def remove_duplicates(arr):
    s = set()
    r = []
    for num in arr:
        if num not in s:
            s.add(num)
            r.append(num)
    
    return r
print(remove_duplicates([1,2,3,3,5]))

#rotate array
def rotate_array(arr, k):
    n = len(arr)
    k = k % n
    return arr[n - k] + arr[n - k]
print(rotate_array([1,2,3,4,5,6], 2))
    
# stirngs
def count_characters(text):
    counts = {}
    for char in text:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1
    return counts
print(count_characters("hello"))

#check if string is anagram
def is_anagram(str1,str2):
    if len(str1) != len(str2):
        return False
    return sorted(str1) == sorted(str2)
print(is_anagram("listen","silent"))
print(is_anagram("hello","world"))


#check the longest word
def longest_word(test):
    words = test.split()
    longest =""
    fo world