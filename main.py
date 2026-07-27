import os
print("1. Shutdown Computer Immediately")
print("2. Shutdown Computer after Given Time")
print("3. Restart Computer Immediately")
print("4. Restart Computer after Given Time")
print("5. Exit")
choice = int(input("Enter Your Choice: "))
if choice == 1:
   os.system("shutdown /s /t 0")
elif choice == 2:
   sec = int(input("Enter Number of Seconds: "))
   os.system(f"shutdown /s /t {sec}")
elif choice == 3:
   os.system("shutdown /r /t 0")
elif choice == 4:
   sec = int(input("Enter Number of Seconds: "))
   os.system(f"shutdown /r /t {sec}")
elif choice == 5:
   exit()
else:
   print("Wrong Choice!")
   
