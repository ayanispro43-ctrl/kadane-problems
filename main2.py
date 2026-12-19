def max_front(n):
    arr = [1]*n + [-1]
    current = best = arr[0]
    for x in arr[1:]:
        if current <0: current = x
        else: current = current + x
        if current > best: best = current
    return best
input("press enter")
print("max_front(3) =",max_front(3))
print("max_front(4) =",max_front(4))
n = int(input("Enter n"))
guess = input("What is max_front(" + str(n) + ")?")
input("press enter")
print("    max_front(" + str(n) + ")=",max_front(n),"your guess",guess)