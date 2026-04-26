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

