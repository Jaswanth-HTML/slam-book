import sys

rows, cols = int(input("Enter number of people you want to enter: ")), 4

slam_book = []
print(slam_book)

for i in range(rows):
    print("\n Enter the slam book %d details in this order (Only): "%(i+1))
    print("'*' means manditory")

    dtls = []
    for j in range(cols):
        if j == 0:
            dtls.append(str(input("Enter name of person* : ")))
            if dtls[j] == '' or dtls[j] == ' ':
                sys.exit("Name is manditory please enter the field")

        if j == 1:
            dtls.append(int(input("Enter phone number of person* : ")))

        if j == 2:
            dtls.append(str(input("Enter favourite color of the person : ")))
            if dtls[j] == '' or dtls[j] == ' ':
                dtls[j] == None
    
        if j == 3:
            dtls.append(str(input("Enter email address of person* : ")))
            if dtls[j] == '' or dtls[j] == ' ':
                sys.exit("Email of the person is manditory")

    slam_book.append(dtls)

print(slam_book)