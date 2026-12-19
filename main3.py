def max_after(n):
    arr = [-n] + [1]*n
    current = best = arr[0]
    for x in arr[1:]:
        if current < 0: current = x
        else:current = current + x
        if current > best: best = current
    return best
input("press enter")
print("max_after(3) =",max_after(3))
print("max_after(4)=",max_after(4))
n =int(input("Enter n"))
guess = input("What is max_after(" + str(n) + ")?")
input("press enter")
print("max_after("+ str(n) + ")=",max_after(n),"your guess:",guess)