class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []

    def add_mark(self, mark):
        try:
            mark = float(mark)
            if mark < 0 or mark > 100:
                raise ValueError("Marks should be between 0 and 100.")
            self.marks_list.append(mark)
        except ValueError as e:
            print("Invalid mark:", e)

    def get_average(self):
        if len(self.marks_list) == 0:
            return 0
        return sum(self.marks_list) / len(self.marks_list)

    def display_info(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks_list)
        print("Average:", self.get_average())


try:
    name = input("Enter student name: ")
    roll_no = int(input("Enter a roll number: "))

    student = Student(name, roll_no)

    for i in range(5):
        mark = input(f"Enter mark {i + 1}: ")
        student.add_mark(mark)

    student.display_info()

except ValueError:
    print("Invalid roll number. Please enter a valid number.")
except Exception as e:
    print("An error occurred:", e)