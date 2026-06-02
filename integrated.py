import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# SMART CAMPUS MANAGEMENT SYSTEM
# =====================================================

students = []

# =====================================================
# 1. Student Registration and Grade Evaluation
# =====================================================
def student_registration():

    print("\n===== STUDENT REGISTRATION =====")

    student_id = input("Enter Student ID: ").strip().upper()

    # Duplicate ID Check
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student_name = input("Enter student name: ")

    try:
        score = float(input("Enter exam score (0-100): "))
    except ValueError:
        print("Invalid score entered!")
        return

    # Grade Evaluation
    if score >= 90 and score <= 100:
        grade = "A"
        remark = "Excellent"

    elif score >= 75:
        grade = "B"
        remark = "Very Good"

    elif score >= 60:
        grade = "C"
        remark = "Good"

    elif score >= 40:
        grade = "D"
        remark = "Average"

    else:
        grade = "F"
        remark = "Needs Improvement"

    # Store Student Record
    student = {
        "id": student_id,
        "name": student_name,
        "score": score,
        "grade": grade,
        "remark": remark,
        "courses": []
    }

    students.append(student)

    # Auto update CSV
    df = pd.DataFrame(students)
    df.to_csv("student_performance.csv", index=False)

    # Output Display
    print("\n--- Student Report ---")
    print("Student ID:", student_id)
    print("Name:", student_name)
    print("Score:", score)
    print("Grade:", grade)
    print("Performance Remark:", remark)


# =====================================================
# 2. Course Enrollment Management
# =====================================================
def course_enrollment():

    print("\n=== Course Enrollment System ===")

    student_id = input("Enter Student ID: ").strip().upper()

    found = False

    for student in students:

        if student["id"] == student_id:

            found = True
            max_courses = 5

            while True:

                if len(student["courses"]) >= max_courses:
                    print("Maximum course limit reached!")
                    break

                course_name = input(
                    "Enter course name (or 'done' to finish): "
                )

                if course_name.lower() == "done":
                    break

                credits = input("Enter credit value: ")

                if not credits.isdigit():
                    print("Invalid credit value! Skipping entry...")
                    continue

                credits = int(credits)

                if credits <= 0:
                    print("Credit must be positive!")
                    continue

                student["courses"].append(
                    (course_name, credits)
                )

                print(
                    f"Course '{course_name}' with "
                    f"{credits} credits added.\n"
                )

    if not found:
        print("Student not found!")


# =====================================================
# 3. Student Record Storage & Management
# =====================================================
def student_records():

    print("\n=== Student Records ===")

    if len(students) == 0:
        print("No students registered.")
        return

    for student in students:

        print("\n----------------------")

        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Score:", student["score"])
        print("Grade:", student["grade"])
        print("Remark:", student["remark"])

        print("\nCourses:")

        if len(student["courses"]) == 0:
            print("No courses enrolled.")

        else:
            for course, credit in student["courses"]:
                print(f"{course} - {credit} credits")

        # Fee Details
        print("\nFee Details:")

        if "total_fee" in student:

            print("Tuition Fee:",
                  student["tuition_fee"])

            print("Hostel Fee:",
                  student["hostel_fee"])

            print("Transport Fee:",
                  student["transport_fee"])

            print("Total Fee:",
                  student["total_fee"])

        else:
            print("Fee not assigned.")
            
# =====================================================
# 4. Searching and Sorting Student Data
# =====================================================
def search_sort_students():

    print("\n===== SEARCH & SORT =====")
    print("1. Search Student ID")
    print("2. Bubble Sort IDs")
    print("3. Selection Sort IDs")

    choice = input("Enter choice: ")

    # Linear Search
    if choice == "1":

        target = input(
            "Enter Student ID to search: "
        ).strip().upper()

        found = False

        for i in range(len(students)):

            if students[i]["id"] == target:

                found = True

                print("\nStudent Found:")
                print(students[i])

                break

        if not found:
            print("Student not found")

    # Bubble Sort
    elif choice == "2":

        student_ids = [
            student["id"]
            for student in students
        ]

        n = len(student_ids)

        for i in range(n):

            for j in range(
                    0,
                    n - i - 1
            ):

                if (
                        student_ids[j]
                        >
                        student_ids[j + 1]
                ):

                    temp = student_ids[j]

                    student_ids[j] = (
                        student_ids[j + 1]
                    )

                    student_ids[j + 1] = temp

        print(
            "Sorted IDs "
            "(Bubble Sort):",
            student_ids
        )

    # Selection Sort
    elif choice == "3":

        student_ids2 = [
            student["id"]
            for student in students
        ]

        n = len(student_ids2)

        for i in range(n):

            min_index = i

            for j in range(
                    i + 1,
                    n
            ):

                if (
                        student_ids2[j]
                        <
                        student_ids2[
                            min_index
                        ]
                ):

                    min_index = j

            temp = student_ids2[i]

            student_ids2[i] = (
                student_ids2[min_index]
            )

            student_ids2[min_index] = temp

        print(
            "Sorted IDs "
            "(Selection Sort):",
            student_ids2
        )


# =====================================================
# 5. Fee Calculation using Functions
# =====================================================
def calculate_fee(
        tuition_fee,
        hostel_fee=0,
        transportation_fee=0
):

    total_fee = (
            tuition_fee
            + hostel_fee
            + transportation_fee
    )

    return total_fee


def fee_management():

    print(
        "\n===== FEE "
        "CALCULATION ====="
    )

    student_id = input(
        "Enter Student ID: "
    ).strip().upper()

    found = False

    for student in students:

        if (
                student["id"]
                == student_id
        ):

            found = True

            try:

                tuition = float(
                    input(
                        "Enter Tuition Fee: "
                    )
                )

                hostel = float(
                    input(
                        "Enter Hostel Fee: "
                    )
                )

                transport = float(
                    input(
                        "Enter Transportation "
                        "Fee: "
                    )
                )

                total = calculate_fee(
                    tuition,
                    hostel,
                    transport
                )

                # Save fee details
                student[
                    "tuition_fee"
                ] = tuition

                student[
                    "hostel_fee"
                ] = hostel

                student[
                    "transport_fee"
                ] = transport

                student[
                    "total_fee"
                ] = total

                print(
                    "\nFee saved "
                    "successfully!"
                )

                print(
                    "Total Fee:",
                    total
                )

            except ValueError:
                print(
                    "Invalid amount!"
                )

            break

    if not found:
        print("Student not found!")


# =====================================================
# 6. File Handling for Academic Records
# =====================================================
def academic_record_file():

    with open(
            "student_records.txt",
            "w"
    ) as file:

        file.write(
            "ID,Name,Marks,Grade\n"
        )

        for student in students:

            file.write(
                f"{student['id']},"
                f"{student['name']},"
                f"{student['score']},"
                f"{student['grade']}\n"
            )

    print(
        "\nStudent records "
        "written to file "
        "successfully."
    )

    print(
        "\nReading stored "
        "records:"
    )

    with open(
            "student_records.txt",
            "r"
    ) as file:

        records = (
            file.readlines()
        )

        for record in records:
            print(record.strip())

# =====================================================
# 7. Directory Scanning with Exception Handling
# =====================================================
class MissingFileOrFolderError(Exception):
    pass


def scan_directory(path):

    try:

        if not os.path.exists(path):

            raise FileNotFoundError(
                f"Invalid directory path: "
                f"{path}"
            )

        print(
            f"\nScanning directory: "
            f"{path}\n"
        )

        for root, dirs, files in os.walk(path):

            level = root.replace(
                path,
                ""
            ).count(os.sep)

            indent = " " * 4 * level

            print(
                f"{indent}"
                f"{os.path.basename(root)}/"
            )

            sub_indent = (
                " " * 4
                * (level + 1)
            )

            for f in files:

                print(
                    f"{sub_indent}"
                    f"{f}"
                )

            # Custom Exception
            if not files and not dirs:

                raise (
                    MissingFileOrFolderError(
                        f"Empty folder "
                        f"detected: {root}"
                    )
                )

    except FileNotFoundError as e:

        print(f"Error: {e}")

    except MissingFileOrFolderError as e:

        print(f"Custom Error: {e}")

    except Exception as e:

        print(
            f"Unexpected Error: "
            f"{e}"
        )


def directory_scanner():

    directory_path = input(
        "Enter the directory "
        "path to scan: "
    )

    scan_directory(
        directory_path
    )


# =====================================================
# 8. Student Performance Analytics
# =====================================================
def performance_analytics():

    try:

        df = pd.read_csv(
            "student_performance.csv"
        )

        print(
            "\n--- Raw Data ---"
        )

        print(df.head())

        print(
            "\n--- Statistical "
            "Summary ---"
        )

        print(df.describe())

        scores = df[
            ["score"]
        ].to_numpy()

        mean_scores = np.mean(
            scores,
            axis=0
        )

        median_scores = np.median(
            scores,
            axis=0
        )

        std_dev_scores = np.std(
            scores,
            axis=0
        )

        print(
            "\n--- NumPy "
            "Analysis ---"
        )

        print(
            "Mean Score:",
            mean_scores
        )

        print(
            "Median Score:",
            median_scores
        )

        print(
            "Standard "
            "Deviation:",
            std_dev_scores
        )

        # Visualization
        plt.bar(
            ["Scores"],
            mean_scores
        )

        plt.title(
            "Average "
            "Student Score"
        )

        plt.ylabel("Score")

        plt.show()

    except FileNotFoundError:

        print(
            "CSV file "
            "not found!"
        )

    except Exception as e:

        print(
            f"Unexpected "
            f"Error: {e}"
        )


# =====================================================
# MAIN MENU
# =====================================================
while True:

    print(
        "\n===== SMART "
        "CAMPUS "
        "APPLICATION ====="
    )

    print(
        "1. Student "
        "Registration "
        "& Grade "
        "Evaluation"
    )

    print(
        "2. Course "
        "Enrollment "
        "Management"
    )

    print(
        "3. Student "
        "Record Storage "
        "& Management"
    )

    print(
        "4. Searching "
        "& Sorting "
        "Student Data"
    )

    print(
        "5. Fee "
        "Calculation "
        "using Functions"
    )

    print(
        "6. File-based "
        "Academic "
        "Record "
        "Management"
    )

    print(
        "7. Directory "
        "Scanning "
        "with Exception "
        "Handling"
    )

    print(
        "8. Student "
        "Performance "
        "Analytics"
    )

    print("9. Exit")

    choice = input(
        "Enter your choice: "
    )

    if choice == "1":
        student_registration()

    elif choice == "2":
        course_enrollment()

    elif choice == "3":
        student_records()

    elif choice == "4":
        search_sort_students()

    elif choice == "5":
        fee_management()

    elif choice == "6":
        academic_record_file()

    elif choice == "7":
        directory_scanner()

    elif choice == "8":
        performance_analytics()

    elif choice == "9":

        print(
            "Exiting Smart "
            "Campus "
            "Application..."
        )

        break

    else:

        print(
            "Invalid choice!"
        )

