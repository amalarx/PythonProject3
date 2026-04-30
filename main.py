import os
import csv
import json


# =========================
# FileManager
# =========================
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")

        if not os.path.exists(self.filename):
            print("Error: students.csv not found.")
            return False

        print("File found: students.csv")
        return True

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")

        if not os.path.exists(folder):
            os.makedirs(folder)
            print("Output folder created:", folder)
        else:
            print("Output folder already exists:", folder)


# =========================
# DataLoader
# =========================
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")

        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.students.append(row)

            print(f"Data loaded successfully: {len(self.students)} students")

        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
        except Exception as e:
            print("Error:", e)

        return self.students

    def preview(self, n=5):
        print("\nFirst", n, "rows:")
        print("------------------------------")

        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")

        print("------------------------------")


# =========================
# DataAnalyser (Variant B)
# =========================
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}

        for s in self.students:
            country = s['country']
            country_counts[country] = country_counts.get(country, 0) + 1

        # сортировка: сначала по количеству, потом по названию
        sorted_countries = sorted(
            country_counts.items(),
            key=lambda x: (-x[1], x[0])
        )

        top3 = sorted_countries[:3]

        self.result = {
            "analysis": "Country Analysis",
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3_countries": [
                {"country": c, "count": cnt} for c, cnt in top3
            ],
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):
        print("\n------------------------------")
        print("Country Analysis")
        print("------------------------------")

        print("Total students :", self.result["total_students"])
        print("Total countries :", self.result["total_countries"])

        print("\nTop 3 Countries:")
        for i, item in enumerate(self.result["top_3_countries"], 1):
            print(f"{i}. {item['country']} : {item['count']}")

        print("------------------------------")

    # Practice 5 часть
    def lambda_map_filter(self):
        print("\n------------------------------")
        print("Lambda / Map / Filter")
        print("------------------------------")

        # filter: GPA > 3.5
        high_gpa = list(filter(lambda s: float(s['GPA']) > 3.5, self.students))
        print("Students with GPA > 3.5 :", len(high_gpa))

        # map: все GPA
        gpa_values = list(map(lambda s: float(s['GPA']), self.students))
        print("GPA values (first 5) :", gpa_values[:5])

        # filter: attendance > 90 (с обработкой ошибок)
        good_attendance = []

        for s in self.students:
            try:
                if float(s['class_attendance_percent']) > 90:
                    good_attendance.append(s)
            except ValueError:
                print(f"Warning: invalid value for student {s['student_id']}")

        print("Students attendance > 90 :", len(good_attendance))
        print("------------------------------")


# =========================
# ResultSaver
# =========================
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)

            print("\nResult saved to", self.output_path)

        except Exception as e:
            print("Error saving file:", e)


# =========================
# MAIN (без логики!)
# =========================
def main():
    fm = FileManager("data/students.csv")

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader("data/students.csv")
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()
    analyser.lambda_map_filter()

    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()

    # тест ошибки (Practice 5)
    print("\nTesting error handling:")
    wrong_loader = DataLoader("wrong_file.csv")
    wrong_loader.load()


if __name__ == "__main__":
    main()