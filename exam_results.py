import os

def data():
    stu_detail = []
    try:
        path = "student.txt"
        print(f"Reading from: {path}")
        if not os.path.exists(path):
            print("File does not exist!")
            return []

        with open(path, "r") as file:
            for line in file:
                print(f"🔹 Raw Line: {repr(line)}")  
                detail = [x.strip() for x in line.strip().split(',')]
                print(f"Parsed Detail: {detail}")

                if not detail or len(detail) != 4:
                    print('Invalid or empty record:', line.strip())
                    continue

                try:
                    mark = int(detail[-1])
                    if mark < 0 or mark > 100:
                        print(f"Skipped Invalid mark for {detail[0]}")
                        continue
                except ValueError:
                    print(f"Skipped Invalid mark for {detail[0]}")
                    continue

                stu_detail.append(detail)

        print(f"Total valid records loaded: {len(stu_detail)}")
        return stu_detail

    except Exception as e:
        print(f"Error occurred during reading file: {e}")
        return []


def grading(mark):
    if mark >= 75:
        return 'A'
    elif mark >= 65:
        return 'B'
    elif mark >= 50:
        return 'C'
    else:
        return 'F'

def results(stu_detail):
    try:
        os.makedirs('results/', exist_ok=True)

        with open('results.txt', 'w') as result:
            for data in stu_detail:
                grade = grading(int(data[-1]))
                data.append(grade)
                result.write(','.join(data) + '\n')

            
            stu_pass = 0
            stu_fail = 0
            marks = []

            for student in stu_detail:
                mark = int(student[3])
                marks.append(mark)
                if student[-1] != 'F':
                    stu_pass += 1
                else:
                    stu_fail += 1

            total_students = len(marks)
            pass_avg = (stu_pass / total_students) * 100
            fail_avg = (stu_fail / total_students) * 100
            average_mark = sum(marks) / total_students
            highest_mark = max(marks)
            lowest_mark = min(marks)

            
            print(f'\nPass Percentage     : {pass_avg:.2f}%')
            print(f'Fail Percentage     : {fail_avg:.2f}%')
            print(f'Average Mark        : {average_mark:.2f}')
            print(f'Highest Mark        : {highest_mark}')
            print(f'Lowest Mark         : {lowest_mark}')

        
            result.write('\n--- Summary Report ---\n')
            result.write(f'Pass Percentage     : {pass_avg:.2f}%\n')
            result.write(f'Fail Percentage     : {fail_avg:.2f}%\n')
            result.write(f'Average Mark        : {average_mark:.2f}\n')
            result.write(f'Highest Mark        : {highest_mark}\n')
            result.write(f'Lowest Mark         : {lowest_mark}\n')

    except Exception as e:
        print(f" Error writing results: {e}")



def searching(stu_detail, stu_id):
    stu_id = stu_id.strip().lower()
    for student in stu_detail:
        if student[0].strip().lower() == stu_id:
            print("\nStudent Found:")
            print(' '.join(student))
            return
    print("Student ID not found.")

def add_student():
    print("\n--- Add New Student Record ---")
    stu_id = input("Enter Student ID: ").strip()
    name = input("Enter Student Name: ").strip()
    subject = input("Enter Subject: ").strip()
    try:
        mark = int(input("Enter Mark (0-100): ").strip())
        if mark < 0 or mark > 100:
            print("Invalid mark! Must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input! Mark must be a number.")
        return

    record = f"{stu_id},{name},{subject},{mark}\n"
    try:
        with open("student.txt", "a") as file:
            file.write(record)
        print("Student record added successfully!")
    except Exception as e:
        print(f"Error adding record: {e}")

def main():
    while True:
        print("\n--- Exam Result Management System ---")
        print("1. Add Student Record")
        print("2. Generate and View Results")
        print("3. Search Student")
        print("4. Exit")
        
        choice = input("\nSelect an option: ").strip()
        
        if choice == '1':
            add_student()
        elif choice == '2':
            students_detail = data()
            if students_detail:
                results(students_detail)
            else:
                print("No records found to process.")
        elif choice == '3':
            students_detail = data()
            if students_detail:
                search = input('\nInput student ID to search: ').strip()
                searching(students_detail, search)
            else:
                print("No records found to search.")
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
