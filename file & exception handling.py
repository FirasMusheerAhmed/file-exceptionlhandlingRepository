try:
    num = int(input("Enter a number: "))
    file = open("data.txt", "w")
    file.write("Number: " + str(num) + "\n")
    file.write("Square: " + str(num*num) + "\n")
    file.close()
    file = open("data.txt", "r")
    print("\n Data from file:")
    print(file.read())
    file.close()
except ValueError:
    print("Please enter a valid number!")

except Exception as e:
    print(" An error occurred:", e)
            