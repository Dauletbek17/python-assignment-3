import os
import csv
import json

# PRACTICE 6 — OOP: Four Classes
#  Task 1 — Class FileManager
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found. Please download the file from LMS.")
            return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if os.path.exists(folder):
            print(f"Output folder already exists: {folder}/")
        else:
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")


#  Task 2 — Class DataLoader
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
        except Exception as e:
            print(f"Error: {e}")
        return self.students

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)
        for row in self.students[:n]:
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
        print("-" * 30)


# Task 3 — Class DataAnalyser
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        gpas = []
        high_performers = 0

        for row in self.students:
            try:
                gpa = float(row['GPA'])
                gpas.append(gpa)
                if gpa > 3.5:
                    high_performers += 1
            except ValueError:
                print(f"Warning: could not convert value for student {row.get('student_id', '?')} — skipping row.")
                continue

        avg_gpa = round(sum(gpas) / len(gpas), 2) if gpas else 0

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "average_gpa": avg_gpa,
            "max_gpa": max(gpas) if gpas else 0,
            "min_gpa": min(gpas) if gpas else 0,
            "high_performers": high_performers
        }
        return self.result

    def print_results(self):
        print("-" * 30)
        print("GPA Analysis")
        print("-" * 30)
        print(f"{'Total students':<20}: {self.result['total_students']}")
        print(f"{'Average GPA':<20}: {self.result['average_gpa']}")
        print(f"{'Highest GPA':<20}: {self.result['max_gpa']}")
        print(f"{'Lowest GPA':<20}: {self.result['min_gpa']}")
        print(f"{'Students GPA>3.5':<20}: {self.result['high_performers']}")
        print("-" * 30)


#  Task 4 — Class ResultSaver
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")



# PRACTICE 5 — Functions, Lambda/Filter, Exception Handling


#  Task A1 — Basic Functions
def check_files():
    print("Checking file...")
    exists = os.path.exists('students.csv')
    if exists:
        print("File found: students.csv")
    else:
        print("Error: students.csv not found.")

    print("Checking output folder...")
    if not os.path.exists('output'):
        os.makedirs('output')
        print("Output folder created: output/")
    else:
        print("Output folder already exists: output/")

    return exists


def load_data(filename):
    print("Loading data...")
    try:
        with open(filename, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            students = list(reader)
        print(f"Data loaded successfully: {len(students)} students")
        return students
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Please check the filename.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []


def preview_data(students, n=5):
    print(f"First {n} rows:")
    print("-" * 30)
    for row in students[:n]:
        print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
    print("-" * 30)


#  Task A2 — Analysis Function
def analyse_gpa(students):
    gpas = []
    high_performers = 0

    for row in students:
        try:
            gpa = float(row['GPA'])
            gpas.append(gpa)
            if gpa > 3.5:
                high_performers += 1
        except ValueError:
            print(f"Warning: could not convert value for student {row.get('student_id', '?')} — skipping row.")
            continue

    avg_gpa = round(sum(gpas) / len(gpas), 2) if gpas else 0

    return {
        "total_students": len(students),
        "average_gpa": avg_gpa,
        "max_gpa": max(gpas) if gpas else 0,
        "min_gpa": min(gpas) if gpas else 0,
        "high_performers": high_performers
    }


#  Task A3 — Lambda / Map / Filter
def lambda_filter_section(students):
    print("-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)

    # filter: GPA > 3.8
    high_gpa = list(filter(lambda s: float(s['GPA']) > 3.8, students))
    print(f"{'Students with GPA > 3.8':<25}: {len(high_gpa)}")

    # map: extract all GPA values
    gpa_values = list(map(lambda s: float(s['GPA']), students))
    print(f"{'GPA values (first 5)':<25}: {gpa_values[:5]}")

    # filter: study_hours_per_day > 4
    hard_workers = list(filter(lambda s: float(s['study_hours_per_day']) > 4, students))
    print(f"{'Students studying > 4 hrs':<25}: {len(hard_workers)}")

    print("-" * 30)


# --- Task A4 — Exception Handling ---
# load_data() handles FileNotFoundError and general Exception
# Test below calls wrong filename to verify it prints error without crashing



# PRACTICE 4 — OS module, CSV reading, JSON saving


# --- Task A1 — Check File and Create Output Folder ---
def p4_check_files():
    print("Checking file...")
    if not os.path.exists('students.csv'):
        print("Error: students.csv not found. Please download the file from LMS.")
        return False
    print("File found: students.csv")

    print("Checking output folder...")
    if not os.path.exists('output'):
        os.makedirs('output')
        print("Output folder created: output/")
    else:
        print("Output folder already exists: output/")
    return True


# --- Task A2 — Read CSV and Preview Data ---
def p4_read_csv():
    with open('students.csv', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        students = list(reader)

    print(f"Total students: {len(students)}")
    print("First 5 rows:")
    print("-" * 30)
    for row in students[:5]:
        print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
    print("-" * 30)
    return students


# --- Task A3 — GPA Analysis ---
def p4_analyse_gpa(students):
    gpas = []
    high_performers = 0

    for row in students:
        gpa = float(row['GPA'])
        gpas.append(gpa)
        if gpa > 3.5:
            high_performers += 1

    avg_gpa = round(sum(gpas) / len(gpas), 2)
    max_gpa = max(gpas)
    min_gpa = min(gpas)

    print("-" * 30)
    print("GPA Analysis")
    print("-" * 30)
    print(f"{'Total students':<20}: {len(students)}")
    print(f"{'Average GPA':<20}: {avg_gpa}")
    print(f"{'Highest GPA':<20}: {max_gpa}")
    print(f"{'Lowest GPA':<20}: {min_gpa}")
    print(f"{'Students GPA>3.5':<20}: {high_performers}")
    print("-" * 30)

    return {
        "analysis": "GPA Statistics",
        "total_students": len(students),
        "average_gpa": avg_gpa,
        "max_gpa": max_gpa,
        "min_gpa": min_gpa,
        "high_performers": high_performers
    }


# --- Task A4 — Save Results to JSON ---
def p4_save_json(result):
    with open('output/result.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=4)

    print("=" * 30)
    print("ANALYSIS RESULT")
    print("=" * 30)
    print(f"{'Analysis':<20}: {result['analysis']}")
    print(f"{'Total students':<20}: {result['total_students']}")
    print(f"{'Average GPA':<20}: {result['average_gpa']}")
    print(f"{'Highest GPA':<20}: {result['max_gpa']}")
    print(f"{'Lowest GPA':<20}: {result['min_gpa']}")
    print(f"{'High performers':<20}: {result['high_performers']}")
    print("=" * 30)
    print("Result saved to output/result.json")


# ==============================================================
# MAIN — Runs everything
# ==============================================================

def main():
    # ----- PRACTICE 4 -----
    if not p4_check_files():
        return
    students = p4_read_csv()
    result = p4_analyse_gpa(students)
    p4_save_json(result)

    # ----- PRACTICE 5 -----
    students5 = load_data('students.csv')
    if students5:
        preview_data(students5)

        result5 = analyse_gpa(students5)
        print("-" * 30)
        print("GPA Analysis")
        print("-" * 30)
        print(f"{'Total students':<20}: {result5['total_students']}")
        print(f"{'Average GPA':<20}: {result5['average_gpa']}")
        print(f"{'Highest GPA':<20}: {result5['max_gpa']}")
        print(f"{'Lowest GPA':<20}: {result5['min_gpa']}")
        print(f"{'Students GPA>3.5':<20}: {result5['high_performers']}")
        print("-" * 30)

        lambda_filter_section(students5)

    # Task A4 — test exception handling with wrong filename
    load_data("wrong_file.csv")

    # ----- PRACTICE 6 -----
    fm = FileManager('students.csv')
    if not fm.check_file():
        print("Stopping program.")
        return
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()


if __name__ == "__main__":
    main()