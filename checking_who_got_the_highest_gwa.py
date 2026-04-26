class StudentGrades:
    def __init__(self, file_name ):
        self.file_name = file_name
        self.students = []

    def read_file(self):
        with open(self.file_name, "r") as file:
            for line in file:
                name, gwa = line.split()
                self.students.append((name, float(gwa)))

    




