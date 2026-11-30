from person import Person


class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = salary
        self.courses = []

        Teacher.teacherCount += 1

    # salary uchun getter ve setter yazin
    # addCourse(self)
    # def __str__(self)
    # def getTeacherCount(cls)