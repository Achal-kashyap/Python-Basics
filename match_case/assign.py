#1 food ordering system

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("You selected Pizza")
    case 2:
        print("You selected Burger")
    case 3:
        print("You selected Pasta")
    case 4:
        print("You selected Sandwich")
    case _:
        print("Invalid Menu Choice")


#2.. Mobile Settings3

choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Wi-Fi Selected")
    case 2:
        print("Bluetooth Selected")
    case 3:
        print("Mobile Data Selected")
    case 4:
        print("Airplane Mode Selected")
    case 5:
        print("Exit Selected")
    case _:
        print("Invalid Setting")


# Q3. ATM Main Menu

choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Check Balance Selected")
    case 2:
        print("Withdraw Money Selected")
    case 3:
        print("Deposit Money Selected")
    case 4:
        print("Change PIN Selected")
    case 5:
        print("Exit Selected")
    case _:
        print("Invalid Choice")


# Q4. Traffic Signal

signal = input("Enter signal: ").lower()

match signal:
    case "red":
        print("Stop")
    case "yellow":
        print("Wait")
    case "green":
        print("Go")
    case _:
        print("Invalid Signal")


# Q5. Student Portal

choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Opening Profile")
    case 2:
        print("Opening Courses")
    case 3:
        print("Opening Marks")
    case 4:
        print("Opening Attendance")
    case 5:
        print("Logging Out")
    case _:
        print("Invalid Choice")


# Q6. Online Shopping Menu

choice = int(input("Enter category: "))

match choice:
    case 1:
        print("Opening Electronics")
    case 2:
        print("Opening Clothing")
    case 3:
        print("Opening Books")
    case 4:
        print("Opening Grocery")
    case 5:
        print("Exit Selected")
    case _:
        print("Invalid Category")


# Q7. Banking Service Selection

choice = int(input("Enter service: "))

match choice:
    case 1:
        print("Opening Account Balance")
    case 2:
        print("Opening Mini Statement")
    case 3:
        print("Opening Fund Transfer")
    case 4:
        print("Opening Bill Payment")
    case 5:
        print("Opening Customer Support")
    case _:
        print("Invalid Service")


# Q8. Movie Ticket Booking

choice = int(input("Enter show: "))

match choice:
    case 1:
        print("Morning Show Selected")
    case 2:
        print("Afternoon Show Selected")
    case 3:
        print("Evening Show Selected")
    case 4:
        print("Night Show Selected")
    case _:
        print("Invalid Show")


# Q9. Weather Advice

weather = input("Enter weather: ").lower()

match weather:
    case "sunny":
        print("Wear sunglasses")
    case "rainy":
        print("Carry an umbrella")
    case "cloudy":
        print("Weather may change")
    case "snowy":
        print("Wear warm clothes")
    case _:
        print("Unknown Weather")


# Q10. Payment Method

payment = input("Enter payment method: ").lower()

match payment:
    case "upi":
        print("UPI Payment Selected")
    case "card":
        print("Card Payment Selected")
    case "cash":
        print("Cash Payment Selected")
    case "wallet":
        print("Wallet Payment Selected")
    case _:
        print("Invalid Payment Method")


# Q11. File Type Detector

extension = input("Enter extension: ").lower()

match extension:
    case "pdf":
        print("Document File")
    case "jpg" | "png":
        print("Image File")
    case "mp3":
        print("Audio File")
    case "mp4":
        print("Video File")
    case _:
        print("Unknown File Type")


# Q12. User Role

role = input("Enter role: ").lower()

match role:
    case "admin":
        print("Full Access")
    case "teacher":
        print("Teacher Dashboard")
    case "student":
        print("Student Dashboard")
    case "guest":
        print("Limited Access")
    case _:
        print("Invalid Role")


# Q13. Weekday or Weekend

day = int(input("Enter day number: "))

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid Day")


# Q14. Customer Support Priority

priority = int(input("Enter priority: "))

match priority:
    case 1 | 2:
        print("Normal Priority")
    case 3 | 4:
        print("Urgent Priority")
    case _:
        print("Invalid Priority")


# Q15. Store Discount Category

level = int(input("Enter membership level: "))

match level:
    case 1 | 2:
        print("Basic Membership")
    case 3 | 4:
        print("Premium Membership")
    case _:
        print("Invalid Membership Level")


# Q16. University Portal

user_type = int(input("Enter user type: "))

match user_type:
    case 1:
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Student Courses")
            case 2:
                print("Opening Student Marks")
            case 3:
                print("Opening Student Attendance")
            case _:
                print("Invalid Option")

    case 2:
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Teacher Students")
            case 2:
                print("Entering Marks")
            case 3:
                print("Opening Teacher Attendance")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid User Type")


# Q17. ATM with Account Type

account = int(input("Enter account type: "))

match account:
    case 1:
        print("Savings Account")

        operation = int(input("Enter operation: "))

        match operation:
            case 1:
                print("Check Balance Selected")
            case 2:
                print("Deposit Selected")
            case 3:
                print("Withdraw Selected")
            case _:
                print("Invalid Operation")

    case 2:
        print("Current Account")

        operation = int(input("Enter operation: "))

        match operation:
            case 1:
                print("Check Balance Selected")
            case 2:
                print("Deposit Selected")
            case 3:
                print("Withdraw Selected")
            case _:
                print("Invalid Operation")

    case _:
        print("Invalid Account Type")


# Q18. E-Commerce Application

category = int(input("Enter category: "))

match category:
    case 1:
        product = int(input("Enter product: "))

        match product:
            case 1:
                print("Mobile Selected")
            case 2:
                print("Laptop Selected")
            case 3:
                print("Headphones Selected")
            case _:
                print("Invalid Product")

    case 2:
        product = int(input("Enter product: "))

        match product:
            case 1:
                print("Shirt Selected")
            case 2:
                print("Jeans Selected")
            case 3:
                print("Shoes Selected")
            case _:
                print("Invalid Product")

    case _:
        print("Invalid Category")


# Q19. Food Delivery Application

category = int(input("Enter category: "))

match category:
    case 1:
        food = int(input("Enter food: "))

        match food:
            case 1:
                print("Paneer Selected")
            case 2:
                print("Dal Selected")
            case 3:
                print("Veg Biryani Selected")
            case _:
                print("Invalid Food")

    case 2:
        food = int(input("Enter food: "))

        match food:
            case 1:
                print("Chicken Biryani Selected")
            case 2:
                print("Chicken Curry Selected")
            case 3:
                print("Fish Fry Selected")
            case _:
                print("Invalid Food")

    case _:
        print("Invalid Category")


# Q20. Simple Calculator

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator: ")

match operator:
    case "+":
        print("Result =", num1 + num2)
    case "-":
        print("Result =", num1 - num2)
    case "*":
        print("Result =", num1 * num2)
    case "/":
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid Operator")


# Q21. Temperature Converter

choice = int(input("Enter choice: "))
temperature = float(input("Enter temperature: "))

match choice:
    case 1:
        result = (temperature * 9 / 5) + 32
        print("Temperature =", result, "F")
    case 2:
        result = (temperature - 32) * 5 / 9
        print("Temperature =", result, "C")
    case _:
        print("Invalid Choice")


# Q22. Unit Converter

choice = int(input("Enter choice: "))
value = float(input("Enter value: "))

match choice:
    case 1:
        print(value * 1000, "meters")
    case 2:
        print(value / 1000, "kilometers")
    case 3:
        print(value * 1000, "grams")
    case 4:
        print(value / 1000, "kilograms")
    case _:
        print("Invalid Choice")


# Q23. ATM Withdrawal

account = int(input("Enter account type: "))

match account:
    case 1:
        print("Savings Account")
        amount = float(input("Enter amount: "))

        if amount > 0:
            print("Withdrawal Request Accepted")
        else:
            print("Invalid Amount") 

    case 2:
        print("Current Account")
        amount = float(input("Enter amount: "))

        if amount > 0:
            print("Withdrawal Request Accepted")
        else:
            print("Invalid Amount")

    case _:
        print("Invalid Account Type")


# Q24. Online Exam Portal

choice = int(input("Enter choice: "))

match choice:
    case 1:
        age = int(input("Enter age: "))
        if age >= 18:
            print("You can start the exam")
        else:
            print("You must be at least 18 years old to start")
    case 2:
        print("Viewing Result")
    case 3:
        print("Exiting Exam Portal")
    case _:
        print("Invalid Choice")



# Q25. Movie Ticket System

ticket_choice = int(input("Enter ticket choice: "))
age = int(input("Enter age: "))

if age < 5:
    print("Free Entry")
else:
    match ticket_choice:
        case 1:
            print("Regular Ticket Selected")
        case 2:
            print("Premium Ticket Selected")
        case 3:
            print("VIP Ticket Selected")
        case _:
            print("Invalid Ticket Choice")



# Q26. Smart Home Controller

device = int(input("Enter device choice: "))

match device:
    case 1:
        print("Light Controller Opened")
    case 2:
        print("Fan Controller Opened")
    case 3:
        print("AC Controller Opened")
    case 4:
        print("TV Controller Opened")
    case _:
        print("Invalid Device")



# Q27. Hospital Department Selection

dept = int(input("Enter department choice: "))

match dept:
    case 1:
        print("General Medicine Selected")
    case 2:
        print("Cardiology Selected")
    case 3:
        print("Orthopedics Selected")
    case 4:
        print("Pediatrics Selected")
    case 5:
        print("Emergency Selected")
    case _:
        print("Invalid Department")



# Q28. Railway Ticket System

choice = int(input("Enter option: "))

match choice:
    case 1:
        print("Book Ticket Selected")
    case 2:
        print("Cancel Ticket Selected")
    case 3:
        print("Check PNR Selected")
    case 4:
        print("Train Schedule Selected")
    case 5:
        print("Exiting...")
    case _:
        print("Invalid Option")



# Q29. Library Management System

choice = int(input("Enter option: "))

match choice:
    case 1:
        print("Search Book Selected")
    case 2:
        print("Issue Book Selected")
    case 3:
        print("Return Book Selected")
    case 4:
        print("View Issued Books Selected")
    case 5:
        print("Exiting Library System")
    case _:
        print("Invalid Option")



# Q30. Food Delivery Order Status

status = input("Enter status: ").strip().lower()

match status:
    case "placed":
        print("Order has been placed successfully")
    case "confirmed":
        print("Order confirmed by restaurant")
    case "preparing":
        print("Your food is being prepared")
    case "out_for_delivery":
        print("Your order is on the way")
    case "delivered":
        print("Order delivered! Enjoy your meal")
    case "cancelled":
        print("Order has been cancelled")
    case _:
        print("Unknown Status")



# Q31. Banking Application with Nested Menu

bank_type = int(input("Enter banking type: "))

match bank_type:
    case 1:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Personal Balance Selected")
            case 2:
                print("Personal Transfer Selected")
            case 3:
                print("Personal Loan Selected")
            case _:
                print("Invalid Option")
    case 2:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Business Balance Selected")
            case 2:
                print("Business Payroll Selected")
            case 3:
                print("Business Loan Selected")
            case _:
                print("Invalid Option")
    case _:
        print("Invalid Banking Type")



# Q32. School Management System

user_type = int(input("Enter role: "))

match user_type:
    case 1:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Student Marks")
            case 2:
                print("Opening Student Attendance")
            case 3:
                print("Opening Student Homework")
            case _:
                print("Invalid Option")
    case 2:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Teacher Enter Marks")
            case 2:
                print("Opening Teacher Attendance")
            case 3:
                print("Opening Teacher Assign Homework")
            case _:
                print("Invalid Option")
    case 3:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Child Marks")
            case 2:
                print("Opening Child Attendance")
            case 3:
                print("Opening Contact Teacher")
            case _:
                print("Invalid Option")
    case _:
        print("Invalid Role")



# Q33. Travel Booking System

transport = int(input("Enter transport choice: "))

match transport:
    case 1:
        opt = int(input("Enter flight class: "))
        match opt:
            case 1:
                print("Economy Class Selected")
            case 2:
                print("Business Class Selected")
            case _:
                print("Invalid Class")
    case 2:
        opt = int(input("Enter train category: "))
        match opt:
            case 1:
                print("Sleeper Class Selected")
            case 2:
                print("AC Class Selected")
            case _:
                print("Invalid Category")
    case 3:
        opt = int(input("Enter bus type: "))
        match opt:
            case 1:
                print("Ordinary Bus Selected")
            case 2:
                print("Volvo Bus Selected")
            case _:
                print("Invalid Bus Type")
    case _:
        print("Invalid Transport Option")



# Q34. Gaming Console Menu

choice = int(input("Enter option: "))

match choice:
    case 1:
        print("Starting Game...")
    case 2:
        print("Loading Game...")
    case 3:
        opt = int(input("Enter settings option: "))
        match opt:
            case 1:
                print("Sound Settings Opened")
            case 2:
                print("Graphics Settings Opened")
            case 3:
                print("Controls Settings Opened")
            case _:
                print("Invalid Settings Option")
    case 4:
        print("Exiting Console...")
    case _:
        print("Invalid Option")



# Q35. Restaurant Ordering System

category = int(input("Enter category: "))

match category:
    case 1:
        item = int(input("Enter starter: "))
        match item:
            case 1:
                print("Soup Selected")
            case 2:
                print("Spring Roll Selected")
            case 3:
                print("Garlic Bread Selected")
            case _:
                print("Invalid Starter")
    case 2:
        item = int(input("Enter main course: "))
        match item:
            case 1:
                print("Pizza Selected")
            case 2:
                print("Pasta Selected")
            case 3:
                print("Biryani Selected")
            case _:
                print("Invalid Main Course")
    case 3:
        item = int(input("Enter dessert: "))
        match item:
            case 1:
                print("Ice Cream Selected")
            case 2:
                print("Cake Selected")
            case 3:
                print("Gulab Jamun Selected")
            case _:
                print("Invalid Dessert")
    case 4:
        item = int(input("Enter drink: "))
        match item:
            case 1:
                print("Coffee Selected")
            case 2:
                print("Tea Selected")
            case 3:
                print("Juice Selected")
            case _:
                print("Invalid Drink")
    case _:
        print("Invalid Category")



# Q36. Digital Payment Application

pay_type = int(input("Enter payment type: "))

match pay_type:
    case 1:
        opt = int(input("Enter UPI option: "))
        match opt:
            case 1:
                print("Scan QR Selected")
            case 2:
                print("Enter UPI ID Selected")
            case _:
                print("Invalid UPI Option")
    case 2:
        opt = int(input("Enter card type: "))
        match opt:
            case 1:
                print("Credit Card Selected")
            case 2:
                print("Debit Card Selected")
            case _:
                print("Invalid Card Type")
    case 3:
        opt = int(input("Enter wallet option: "))
        match opt:
            case 1:
                print("Add Money Selected")
            case 2:
                print("Pay Using Wallet Selected")
            case _:
                print("Invalid Wallet Option")
    case _:
        print("Invalid Payment Type")



# Q37. Online Learning Platform

field = int(input("Enter field: "))

match field:
    case 1:
        sub = int(input("Enter programming course: "))
        match sub:
            case 1:
                print("Python Course Selected")
            case 2:
                print("Java Course Selected")
            case 3:
                print("C++ Course Selected")
            case _:
                print("Invalid Course")
    case 2:
        sub = int(input("Enter math course: "))
        match sub:
            case 1:
                print("Algebra Selected")
            case 2:
                print("Calculus Selected")
            case 3:
                print("Statistics Selected")
            case _:
                print("Invalid Course")
    case 3:
        sub = int(input("Enter communication course: "))
        match sub:
            case 1:
                print("English Selected")
            case 2:
                print("Presentation Selected")
            case 3:
                print("Interview Skills Selected")
            case _:
                print("Invalid Course")
    case _:
        print("Invalid Field")



# Q38. Smart Vehicle Dashboard

sys_choice = int(input("Enter option: "))

match sys_choice:
    case 1:
        opt = int(input("Engine option: "))
        match opt:
            case 1:
                print("Engine Started")
            case 2:
                print("Engine Stopped")
            case _:
                print("Invalid Engine Option")
    case 2:
        opt = int(input("Lights option: "))
        match opt:
            case 1:
                print("Headlights Turned On")
            case 2:
                print("Indicators Activated")
            case 3:
                print("Hazard Lights Activated")
            case _:
                print("Invalid Light Option")
    case 3:
        opt = int(input("Music option: "))
        match opt:
            case 1:
                print("Playing Music")
            case 2:
                print("Music Paused")
            case 3:
                print("Next Track")
            case 4:
                print("Previous Track")
            case _:
                print("Invalid Music Option")
    case 4:
        opt = int(input("Navigation option: "))
        match opt:
            case 1:
                print("Navigation Started")
            case 2:
                print("Navigation Stopped")
            case _:
                print("Invalid Navigation Option")
    case _:
        print("Invalid System Option")



# Q39. Employee Portal

role = int(input("Enter choice: "))

match role:
    case 1:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Viewing Profile")
            case 2:
                days = int(input("Enter number of leave days: "))
                if days > 0:
                    print("Leave Request Submitted")
                else:
                    print("Invalid Leave Days")
            case 3:
                print("Viewing Salary")
            case _:
                print("Invalid Option")
    case 2:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Viewing Team")
            case 2:
                print("Approving Leave")
            case 3:
                print("Viewing Reports")
            case _:
                print("Invalid Option")
    case _:
        print("Invalid Role")



# Q40. Complete Mini Application — College Portal

role = int(input("Enter role: "))

match role:
    case 1:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Student Profile")
            case 2:
                print("Opening Student Marks")
            case 3:
                print("Opening Student Attendance")
            case 4:
                print("Opening Student Courses")
            case _:
                print("Invalid Option Choice")
    case 2:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Students List")
            case 2:
                print("Opening Enter Marks")
            case 3:
                print("Opening Teacher Attendance")
            case 4:
                print("Opening Teacher Courses")
            case _:
                print("Invalid Option Choice")
    case 3:
        opt = int(input("Enter option: "))
        match opt:
            case 1:
                print("Opening Fees Management")
            case 2:
                print("Opening Admissions Section")
            case 3:
                print("Opening Notices Board")
            case 4:
                print("Opening Departments Information")
            case _:
                print("Invalid Option Choice")
    case _:
        print("Invalid Role Selection")