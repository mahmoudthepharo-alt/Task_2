largest = None
smallest = None

while True:
    num = int(input("Enter a number (-1 to stop): "))
    
    if num == -1:
        break
    
    if num > largest:
        largest = num
    
    if num < smallest:
        smallest = num

if largest is not None and smallest is not None:
    print("Largest number:", largest)
    print("Smallest number:", smallest)
else:
    print("No numbers were entered.")