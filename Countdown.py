import time


def countdown(t):
    while t > 0:
        mins, secs = divmod(t, 60)
        print("{:02d}:{:02d}".format(mins, secs), end="\r", flush=True)
        time.sleep(1)
        t -= 1
    
    print("Fire in the hole!!")


if __name__ == "__main__":
    duree = int(input("Entrez la durée en secondes : "))
    countdown(duree)