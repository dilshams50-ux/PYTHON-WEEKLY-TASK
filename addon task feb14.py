def input_employee():
    name = input("Enter employee name: ")
    basic = float(input("Enter basic salary: "))
    return name, basic

def calculate_gross(basic):
    hra = basic * 0.20
    da = basic * 0.10
    return basic + hra + da

def calculate_deduction(gross):
    tax = gross * 0.05
    return tax

def display_salary(name, gross, deduction):
    net_salary = gross - deduction
    print("\nEmployee Name:", name)
    print("Gross Salary:", gross)
    print("Deduction:", deduction)
    print("Net Salary:", net_salary)

# Main flow
name, basic = input_employee()
gross = calculate_gross(basic)
deduction = calculate_deduction(gross)
display_salary(name, gross, deduction)



#2.Student Result Processing System

def input_marks():
    m1 = int(input("Enter mark 1: "))
    m2 = int(input("Enter mark 2: "))
    m3 = int(input("Enter mark 3: "))
    return m1, m2, m3

def calculate_total_avg(m1, m2, m3):
    total = m1 + m2 + m3
    avg = total / 3
    return total, avg

def assign_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"

def display_result(total, avg, grade):
    print("\nTotal:", total)
    print("Average:", avg)
    print("Grade:", grade)

m1, m2, m3 = input_marks()
total, avg = calculate_total_avg(m1, m2, m3)
grade = assign_grade(avg)
display_result(total, avg, grade)


#3.Simple Banking Application

balance = 0

def deposit(amount):
    global balance
    balance += amount
    print("Deposited:", amount)

def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        print("Withdrawn:", amount)
    else:
        print("Insufficient balance")

def check_balance():
    print("Current Balance:", balance)


#4.Online Shopping Cart System

cart = []

def add_item(price):
    cart.append(price)
    print("Item added:", price)

def remove_item(price):
    if price in cart:
        cart.remove(price)
        print("Item removed:", price)
    else:
        print("Item not found")

def calculate_total():
    return sum(cart)

def apply_discount(total):
    if total > 1000:
        return total * 0.90
    return total

# Main flow
add_item(500)
add_item(700)
total = calculate_total()
final_amount = apply_discount(total)

print("\nTotal Bill:", total)
print("Final Amount after Discount:", final_amount)



#5.Employee Attendance Management System
attendance = {}

def mark_attendance(name, present=True):
    attendance[name] = attendance.get(name, 0) + (1 if present else 0)

def calculate_working_days(name):
    return attendance.get(name, 0)

def attendance_report():
    print("\nAttendance Report")
    for name, days in attendance.items():
        print(name, ":", days, "days")



#6.Electricity Bill Calculation System
def input_units():
    return int(input("Enter units consumed: "))

def calculate_bill(units):
    if units <= 100:
        return units * 1.5
    elif units <= 200:
        return (100 * 1.5) + (units - 100) * 2.5
    else:
        return (100 * 1.5) + (100 * 2.5) + (units - 200) * 4

def bill_summary(units, bill):
    print("\nUnits:", units)
    print("Total Bill:", bill)
units = input_units()
bill = calculate_bill(units)
bill_summary(units, bill)



#7.Payroll Management System
employees = {}

def add_employee(emp_id, name, basic_salary):
    employees[emp_id] = {"name": name, "basic": basic_salary}

def calculate_salary(emp_id, bonus=0, deduction=0):
    basic = employees[emp_id]["basic"]
    return basic + bonus - deduction

def payroll_report():
    print("\nPayroll Report")
    for emp_id, data in employees.items():
        salary = calculate_salary(emp_id)
        print(data["name"], ":", salary)


#8.Library Management System
library = []

def add_book(book):
    library.append(book)

def issue_book(book):
    if book in library:
        library.remove(book)
        print("Book issued:", book)
    else:
        print("Book not available")

def return_book(book):
    library.append(book)
    print("Book returned:", book)

def search_book(book):
    if book in library:
        print("Book available")
    else:
        print("Book not found")
        
        
#9.Online Exam Evaluation System
def validate_answers(correct, student):
    score = 0
    for c, s in zip(correct, student):
        if c == s:
            score += 1
    return score

def calculate_grade(score):
    if score >= 8:
        return "A"
    elif score >= 5:
        return "B"
    else:
        return "Fail"

correct_answers = ['A', 'B', 'C', 'D']
student_answers = ['A', 'B', 'A', 'D']

score = validate_answers(correct_answers, student_answers)
grade = calculate_grade(score)

print("Score:", score)
print("Grade:", grade)


#10.Configurable Billing Engine
def billing_engine(amount, tax_function):
    tax = tax_function(amount)
    return amount + tax

def india_tax(amount):
    return amount * 0.18

def us_tax(amount):
    return amount * 0.10

bill1 = billing_engine(1000, india_tax)
bill2 = billing_engine(1000, us_tax)

print("India Bill:", bill1)
print("US Bill:", bill2)



#11.Modular Reporting System
def sales_report():
    print("Sales Report Generated")

def inventory_report():
    print("Inventory Report Generated")

def employee_report():
    print("Employee Report Generated")

def generate_report(report_function):
    report_function
    
generate_report(sales_report)
generate_report(inventory_report)
generate_report(employee_report)

#12.Menu-Driven Utility Application

#calculator
def calculator():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("1.Add  2.Subtract  3.Multiply  4.Divide")
    choice = int(input("Choose operation: "))

    if choice == 1:
        print("Result:", a + b)
    elif choice == 2:
        print("Result:", a - b)
    elif choice == 3:
        print("Result:", a * b)
    elif choice == 4:
        print("Result:", a / b)
    else:
        print("Invalid choice")
        
        
#string
def string_operations():
    s = input("Enter a string: ")

    print("1.Uppercase  2.Lowercase  3.Length")
    choice = int(input("Choose operation: "))

    if choice == 1:
        print(s.upper())
    elif choice == 2:
        print(s.lower())
    elif choice == 3:
        print(len(s))
    else:
        print("Invalid choice")
        
  # Number Utilities
  def number_utilities():
    n = int(input("Enter a number: "))

    print("1.Even/Odd  2.Square")
    choice = int(input("Choose operation: "))

    if choice == 1:
        print("Even" if n % 2 == 0 else "Odd")
    elif choice == 2:
        print("Square:", n * n)
    else:
        print("Invalid choice")



#Central Menu Controller
def menu():
    while True:
        print("\n--- Utility Menu ---")
        print("1.Calculator")
        print("2.String Operations")
        print("3.Number Utilities")
        print("4.Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            calculator()
        elif choice == 2:
            string_operations()
        elif choice == 3:
            number_utilities()
        elif choice == 4:
            print("Exiting application")
            break
        else:
            print("Invalid choice")
