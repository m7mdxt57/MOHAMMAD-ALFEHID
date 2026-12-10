"""Course information: a base class and a derived class (inheritance)."""


class Course:
    def __init__(self, number, title):
        self.number = number
        self.title = title

    def return_info(self):
        return self.number, self.title


class OfferedCourse(Course):
    def __init__(self, number, title, instructor_name, location, class_time):
        super().__init__(number, title)
        self.instructor_name = instructor_name
        self.location = location
        self.class_time = class_time


if __name__ == "__main__":
    course_number = input()
    course_title = input()
    o_course_number = input()
    o_course_title = input()
    instructor_name = input()
    location = input()
    class_time = input()

    my_course = Course(course_number, course_title)
    info = my_course.return_info()
    print('Course Information:')
    print(f'   Course Number: {info[0]}')
    print(f'   Course Title: {info[1]}')

    my_offered_course = OfferedCourse(o_course_number, o_course_title, instructor_name, location, class_time)
    info = my_offered_course.return_info()
    print('Course Information:')
    print(f'   Course Number: {info[0]}')
    print(f'   Course Title: {info[1]}')
    print(f'   Instructor Name: {my_offered_course.instructor_name}')
    print(f'   Location: {my_offered_course.location}')
    print(f'   Class Time: {my_offered_course.class_time}')
