import time


def countdown(t):
    while t > 0:
        mins, secs = divmod(t, 60)
        print("{:02d}:{:02d}".format(mins, secs), end="\r")
        time.sleep(1)
        t -= 1
    if(t==0):
        print("Fire in the hole!!")
    else:
        print("The time has to be a positive number!")


if __name__ == "__main__":
    length = int(input("Enter the time in seconds : "))
    countdown(length)