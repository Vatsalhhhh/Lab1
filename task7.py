class Error(Exception):
    pass

class ValueTooSmallError(Error):
    pass

class ValueTooLargeError(Error):
    pass

number = 10
while True:
    try:
        guess = int(input("Enter a number: "))
        if guess == number:
            break
        elif guess < number:
            raise ValueTooSmallError
        elif guess > number:
            raise ValueTooLargeError
    except ValueTooSmallError:
        print("This value is too small, try again!")
    except ValueTooLargeError:
        print("This value is too large, try again!")

print("Congratulations! You guessed it correctly.")