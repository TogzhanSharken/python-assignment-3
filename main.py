import os
import csv
import json


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")

        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found. Please check the file.")
            return False

    def create_output_folder(self, folder="output"):
        print("Checking output folder...")

        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students

        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            return []

        except Exception as e:
            print("Error while loading file:", e)
            return []

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)

        for student in self.students[:n]:
            print(
                f"{student['student_id']} | "
                f"{student['age']} | "
                f"{student['gender']} | "
                f"{student['country']} | "
                f"GPA: {student['GPA']}"
            )

        print("-" * 30)


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}

        for student in self.students:
            try:
                country = student["country"].strip()

                if country in country_counts:
                    country_counts[country] += 1
                else:
                    country_counts[country] = 1

            except Exception:
                continue

        top_3 = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:3]

        self.result = {
            "analysis": "Country Analysis",
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3_countries": [
                {
                    "country": item[0],
                    "count": item[1]
                }
                for item in top_3
            ],
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):
        print("-" * 30)
        print("Country Analysis")
        print("-" * 30)

        print(f"Total students : {self.result['total_students']}")
        print(f"Total countries : {self.result['total_countries']}")

        print("-" * 30)
        print("Top 3 Countries:")

        for i in range(len(self.result["top_3_countries"])):
            item = self.result["top_3_countries"][i]
            print(f"{i + 1}. {item['country']} : {item['count']}")

        print("-" * 30)

    def lambda_filter_demo(self):
        print("-" * 30)
        print("Lambda / Map / Filter")
        print("-" * 30)

        high_gpa = list(
            filter(
                lambda s: self.safe_float(s["GPA"]) > 3.5,
                self.students
            )
        )

        gpa_values = list(
            map(
                lambda s: self.safe_float(s["GPA"]),
                self.students
            )
        )

        good_attendance = list(
            filter(
                lambda s: self.safe_float(
                    s["class_attendance_percent"]
                ) > 90,
                self.students
            )
        )

        print(f"GPA > 3.5 : {len(high_gpa)}")
        print(f"GPA values (first 5) : {gpa_values[:5]}")
        print(
            f"class_attendance_percent > 90 : "
            f"{len(good_attendance)}"
        )

        print("-" * 30)

    def safe_float(self, value):
        try:
            return float(value)
        except ValueError:
            return 0
        except TypeError:
            return 0


class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as file:
                json.dump(self.result, file, indent=4)

            print(f"Result saved to {self.output_path}")

        except Exception as e:
            print("Error while saving file:", e)


def main():
    file_manager = FileManager("students.csv")

    if not file_manager.check_file():
        print("Stopping program.")
        return

    file_manager.create_output_folder()

    loader = DataLoader("students.csv")
    loader.load()

    if len(loader.students) == 0:
        return

    loader.preview()

    analyser = DataAnalyser(loader.students)
    analyser.analyse()
    analyser.print_results()
    analyser.lambda_filter_demo()

    test_loader = DataLoader("wrong_file.csv")
    test_loader.load()

    saver = ResultSaver(
        analyser.result,
        "output/result.json"
    )
    saver.save_json()


if __name__ == "__main__":
    main()