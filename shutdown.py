import os
def shut_down():
    os.system("shutdown /s /t 1")
ans = input("Would you like to shutdown your computer?")
while True:
    if ans == "yes":
        shut_down()
        break
    else:
        ans = input("Would you like to shutdown your computer?")