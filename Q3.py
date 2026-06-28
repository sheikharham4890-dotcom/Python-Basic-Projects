def manage_marks():
    marks = []
    
    while len(marks) < 5:
        try:
            mark = float(input("Enter a mark: "))
            marks.append(mark)
        except ValueError:
            print("Invalid input. Enter a number:")


    total = 0
    for i in marks:
        total += i
        
    avg = total / len(marks)

    print("Average:", avg)
    print("Highest:", max(marks))
    print("Lowest:", min(marks))

    marks.sort(reverse=True)
    print("Marks in descending order:", marks)

manage_marks()



