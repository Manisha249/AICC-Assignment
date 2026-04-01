# FizzBuzz with automatic counting

def fizz_buzz():
    counts = {"Fizz": 0, "Buzz": 0, "FizzBuzz": 0}

    for num in range(1, 51):
        output = ""

        if num % 3 == 0:
            output += "Fizz"
        if num % 5 == 0:
            output += "Buzz"

        if output == "":
            print(num)
        else:
            print(output)
            counts[output] += 1

    # Print summary
    print("\n===== Count Summary =====")
    for key, value in counts.items():
        print(f"{key} occurred {value} times")


# Run the function
fizz_buzz()