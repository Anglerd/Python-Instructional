"""This is a simple Python script that demonstrates basic data types and functions."""

def simple_print(print_string, string2):
    """This is a simple function that prints a message."""
    print(print_string, string2)

class Student:
    """This is a simple class that represents a student."""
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

if __name__ == "__main__":
    # simple_print("This is a simple function call.", "This is the second string.")
    # print("This is the main module.")
    """
    two_string = "Hello" + "World!"
    print(two_string)
    print("Hello", "World!", "This string comes after the first two strings.")
    simple_print("This is a simple function call.", "This is the second string.")
    a_string = "Hello, World!😈"
    an_integer = 3
    a_float = 3.0
    a_boolean = True
    a_none = None
    new_string = a_string + str(an_integer)
    print(new_string)
    some_num = an_integer + a_float
    print(some_num)
    another_num = an_integer + a_boolean
    print(another_num)
    float_num = a_float + a_boolean
    print(float_num)
    print(bool(a_string))
    false_string = ""
    false_int = 0
    false_float = 0.0
    false_bool = False
    false_none = None
    print(bool(false_none))
    if a_string:
        print("This string is not empty.")
    """
    this_student = Student("Tomas", 32, "male", 4, 50)
    this_other_student = Student("Sally", 30, "female", 4, 90)
    print(this_student)
    this_student.graduate()
    this_other_student.graduate()
    this_student.score = 80
    this_student.graduate()
    this_other_student.graduate()
    print(this_student)
    print(this_other_student)
    student_list = [this_student, this_other_student]
    student_list.append(Student("John", 25, "male", 3, 60))
    print(student_list)
    print("This is a string that will be multiplied by 3:" * 3)