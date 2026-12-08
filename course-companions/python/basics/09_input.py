raw = input("Enter a whole-number mark: ")
try:
    mark = int(raw)
except ValueError:
    print("Please enter a whole number.")
else:
    if 0 <= mark <= 100:
        print(f"Recorded {mark}")
    else:
        print("Use a mark from 0 to 100.")
