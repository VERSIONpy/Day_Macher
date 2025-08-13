A = int(input("Enter a day: "))
match A:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thurday")
    case 5:
        print("Fraiday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _ :
        print("Invalid day")

match A:
    case 1|2|3|4|5:
        print("Dang man ! make ur weekday productive")
    case 6|7:
        print("HEHEHE Enjoy your weekend")