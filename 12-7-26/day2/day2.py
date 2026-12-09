# import day2part2

def get_input(prompt, type_converter):
    while True:
        try:
            return type_converter(input(f"{prompt}\n"))
        except ValueError:
            print(f"You did not type a valid value of type {type_converter}")

class Student:
    def __init__(self, name, age, gender, grade, score):
        self.name = name
        self.age = age
        self.gender = gender
        self.grade = grade
        self.score = score

    def __str__(self):
        return f"This is {self.name}, they are {self.age} years old. They are a {self.gender} student in grade {self.grade} their current score is {self.score}."

    def graduate(self):
        graduating_score = 70
        if self.score >= graduating_score: # the graduating score is 70
            self.grade += 1
            print(f"{self.name} has graduated to grade {self.grade}.")
        else:
            print(f"{self.name} could not graduate. Their current score is {self.score}. They require a {graduating_score} to graduate.")

    def update_score(self, new_score):
        print(f"{self.name}'s score is currently {self.score}. Updating their score with a new score of {new_score}.", end=" ")
        self.score = (self.score + new_score) / 2
        print(f"{self.name}'s score has been updated to {self.score}.")

# print(day2part2.calls_crash(0))
if __name__ == "__main__":
    """
    print("Today we will get input from a user")
    user_input = get_input("Type your favorite number", int)
    print(f"Your favorite number is: {user_input}")
    print(f"Your favorite number + 5 is: {user_input + 5}")
    user_input = get_input("Type your favorite decimal number", float)
    print(f"Your favorite decimal number is: {user_input}")
    print(f"Your favorite decimal number + 5 is: {user_input + 5}")
    user_input = get_input("Type your truth (empty for False)", bool)
    print(f"Your truth is: {user_input}")
    """
    # some_student = Student("Tomas", 32, "male", 4, 50)
    student_name = input("Type the student's name")
    print(type(student_name))
    student_age = get_input("Type the student's age", int)
    print(type(student_age))
    student_gender = get_input("Type the student's gender", str)
    print(type(student_gender))
    student_grade = get_input("Type the student's grade year", int)
    print(type(student_grade))
    student_score = get_input("Type the student's grade score", float)
    print(type(student_score))
    this_student = Student(age=student_age, gender=student_gender, grade=student_grade, score=student_score, name=student_name)
    print(type(this_student))
    print(this_student)
    this_student.graduate()
    this_student.update_score(get_input("Type the student's new score", float))
    this_student.graduate()
    print(this_student)