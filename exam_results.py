import os

def data():
    stu_detail = []
    try:
        path = "/home/uki-technology-school/Desktop/Python/Assignment/student.txt"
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
        os.makedirs('/home/uki-technology-school/Desktop/Python/Assignment/', exist_ok=True)

        with open('/home/uki-technology-school/Desktop/Python/Assignment/results.txt', 'w') as result:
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


students_detail = data()

if students_detail:
    results(students_detail)
else:
    print("No records found")

search = input('\nInput student ID to search: ').strip()
searching(students_detail, search)
