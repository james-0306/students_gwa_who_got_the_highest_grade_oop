from unittest import result


class StudentGrades:
    def __init__(self, file_name ):
        self.file_name = file_name
        self.students = []

    def read_file(self):
        with open(self.file_name, "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) == 2:
                    name,gwa = parts
                    self.students.append((name, float(gwa)))

    def highest_gwa(self):
        if not self.students:
            return None

        best_student = self.students[0]

        for student in self.students:
            if student[1] < best_student[1]:
                best_student = student

        return best_student

    def display_results(self):
        results = self.highest_gwa()

        if result is None:
            print("No student found")
        else:
            name,gwa = result
            print(f"{name} has gwa {gwa}")

