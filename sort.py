# Name : Mahale Sakshi Baban 
# Roll No :81
# Class : SE-B
#






def bubble(c):
   
    n = len(c)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if c[j] > c[j + 1]:
                c[j], c[j + 1] = c[j + 1], c[j]
    print("Salary of employees after Bubble Sort:")
    for i in range(n):
        print(f"Salary of employee {i+1}: {c[i]}")


def selection(c):
    
    n = len(c)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if c[min_i] > c[j]:
                min_i = j
        c[i], c[min_i] = c[min_i], c[i]

    print("Salary of employees after Selection Sort:")
    for i in range(n):
        print(f"Salary of employee {i+1}: {c[i]}")


def top5_bubble(c):
    c = c.copy()
    n = len(c)
   
    for i in range(n - 1):
        for j in range(n - i - 1):
            if c[j] > c[j + 1]:
                c[j], c[j + 1] = c[j + 1], c[j]

    print("\nTop 5 salaries (Bubble Sort):")
    for i in range(n - 1, max(n - 6, -1), -1):
        print(c[i])


def top5_selection(c):
    c = c.copy()
    n = len(c)
   
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if c[min_i] > c[j]:
                min_i = j
        c[i], c[min_i] = c[min_i], c[i]

    print("Top 5 salaries (Selection Sort):")
    for i in range(n - 1, max(n - 6, -1), -1):
        print(c[i])


# Main Program
com = []
e = int(input("Enter total number of employees in company: "))

for i in range(e):
    s = float(input(f"Enter the salary of employee {i+1}: "))
    com.append(s)

print("\nOriginal Salaries:", com)

while True:
    print("\nMENU")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Top 5 Salaries (Bubble Sort)")
    print("4. Top 5 Salaries (Selection Sort)")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        bubble(com)
    elif ch == 2:
        selection(com)
    elif ch == 3:
        top5_bubble(com)
    elif ch == 4:
        top5_selection(com)
    elif ch == 5:
        break
    else:
        print("Invalid choice. Please try again.")


'''  
Enter total number of employees in company: 5
Enter the salary of employee 1: 98
Enter the salary of employee 2: 46
Enter the salary of employee 3: 35
Enter the salary of employee 4: 87
Enter the salary of employee 5: 23

Original Salaries: [98.0, 46.0, 35.0, 87.0, 23.0]

MENU
1. Bubble Sort
2. Selection Sort
3. Top 5 Salaries (Bubble Sort)
4. Top 5 Salaries (Selection Sort)
5. Exit
Enter your choice: 1
Salary of employees after Bubble Sort:
Salary of employee 1: 23.0
Salary of employee 2: 35.0
Salary of employee 3: 46.0
Salary of employee 4: 87.0
Salary of employee 5: 98.0

MENU
1. Bubble Sort
2. Selection Sort
3. Top 5 Salaries (Bubble Sort)
4. Top 5 Salaries (Selection Sort)
5. Exit
Enter your choice: 2
Salary of employees after Selection Sort:
Salary of employee 1: 23.0
Salary of employee 2: 35.0
Salary of employee 3: 46.0
Salary of employee 4: 87.0
Salary of employee 5: 98.0

MENU
1. Bubble Sort
2. Selection Sort
3. Top 5 Salaries (Bubble Sort)
4. Top 5 Salaries (Selection Sort)
5. Exit
Enter your choice: 3

Top 5 salaries (Bubble Sort):
98.0
87.0
46.0
35.0
23.0

MENU
1. Bubble Sort
2. Selection Sort
3. Top 5 Salaries (Bubble Sort)
4. Top 5 Salaries (Selection Sort)
5. Exit
Enter your choice: 4
Top 5 salaries (Selection Sort):
98.0
87.0
46.0
35.0
23.0

MENU
1. Bubble Sort
2. Selection Sort
3. Top 5 Salaries (Bubble Sort)
4. Top 5 Salaries (Selection Sort)
5. Exit
Enter your choice: 5
'''