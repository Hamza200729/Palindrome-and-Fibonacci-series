def palindrome(num):
    j = -1
    numlen = len(num)
    for i in range(numlen//2):
        if num[i] == num[j]:
            j = j -1
        else:
            sampleOutput = f"{num} Is not a palindrome"
            break
    else:
        sampleOutput = f"{num} Is a palindrome"
    return sampleOutput

# n = input("Enter a number: ")
# print(palindrome(n))
# value = palindrome("1221")
# print(value)


# FIBONACCI SERIES
def funFibonacci(num):
    n1 = 0
    n2 = 1
    for i in range(num-2):
        print(n1,end='**')
        n3 = n1 + n2
        print(n3 , end = '**')
        n1 , n2 = n2 , n3
    return

n = int(input('How mny numbers in the series: '))
funFibonacci(n)