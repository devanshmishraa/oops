class Student:

    def __init__(self, marks):
        self._marks = marks
    
    @property
    def marks(self):
        return (self._marks)

    @marks.setter
    def marks(self, marks):
        if 0<marks<100:
            self._marks = marks
        else:
            print("Not a valid input")

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"


s = Student(85)
print(s.marks)

s.marks = 95
print(s.marks)

print(s.grade())