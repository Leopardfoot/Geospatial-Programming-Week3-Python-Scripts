# Chapter 6 Hypotenuse function
import math

def hypotenuse(a, b):
    #a**2 + b**2 = c**2
    length = a**2 + b**2
    # print(length) debug to see if sum of two squares is proper
    ans = math.sqrt(length)
    # print(ans) debug to see if squareroot is proper
    return ans

hypotenuse(3, 4)
