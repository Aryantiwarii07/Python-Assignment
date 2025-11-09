import statistics

def show_menu():
    
    print("Welcome to GradeBook Analyzer")
    
    print("Analyze student grades quickly and efficiently!\n")

def input_student_data():
    while True:
        try:
            n = int(input("Enter the number of students: "))
            if n > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    marks = {}
    for i in range(1, n+1):
        name = input(f"Enter name of student #{i}: ").strip()
        while True:
            try:
                score = float(input(f"Enter marks for {name}: "))
                if 0 <= score <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid number. Please enter numeric marks.")
        marks[name] = score
    return marks

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    name = max(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]

def find_min_score(marks_dict):
    name = min(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]

def show_statistics(marks):
    print("\n--- Statistics ---")
    print(f"Average Marks : {calculate_average(marks):.2f}")
    print(f"Median Marks  : {calculate_median(marks):.2f}")
    top_name, top_score = find_max_score(marks)
    low_name, low_score = find_min_score(marks)
    print(f"Highest Score : {top_name} ({top_score})")
    print(f"Lowest Score  : {low_name} ({low_score})")

def assign_grades(marks):
    grades = {}
    for name, score in marks.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

def grade_distribution(grades):
    summary = {}
    for grade in grades.values():
        summary[grade] = summary.get(grade, 0) + 1
    return summary

def get_pass_fail_lists(marks):
    passed_students = [name for name, m in marks.items() if m >= 40]
    failed_students = [name for name, m in marks.items() if m < 40]
    return passed_students, failed_students

def display_table(marks, grades):
    print("\n--- Student Grade Table ---")
    print(f"{'Name':<15}{'Marks':<10}{'Grade':<6}")
    print("-"*32)
    for name in marks:
        print(f"{name:<15}{marks[name]:<10.2f}{grades[name]:<6}")
    print("-"*32)

def main():
    show_menu()
    while True:
        marks = input_student_data()

        show_statistics(marks)

        grades = assign_grades(marks)
        summary = grade_distribution(grades)

        print("\n--- Grade Distribution ---")
        for grade, count in sorted(summary.items()):
            print(f"Grade {grade}: {count} student(s)")

        passed, failed = get_pass_fail_lists(marks)
        print("\n--- Pass/Fail Summary ---")
        print(f"Passed ({len(passed)}): {', '.join(passed) if passed else 'None'}")
        print(f"Failed ({len(failed)}): {', '.join(failed) if failed else 'None'}")
        display_table(marks, grades)

        choice = input("\nDo you want to analyze another class? (y/n): ").strip().lower()
        if choice not in ('y', 'yes'):
            print("\nThank you for using GradeBook Analyzer!")
            break
if __name__ == "__main__":
    main()
    