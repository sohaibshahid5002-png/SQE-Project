import unittest
from student_system import add_student, search_student, update_marks, delete_student, students

class TestStudentSystem(unittest.TestCase):

    def setUp(self):
        students.clear()

    def test_add_student(self):
        self.assertEqual(add_student("1", "Ali", 80), "Student added successfully")

    def test_duplicate_student(self):
        add_student("1", "Ali", 80)
        self.assertEqual(add_student("1", "Ali", 80), "Student already exists")

    def test_search_student(self):
        add_student("2", "Sara", 90)
        self.assertEqual(search_student("2")["name"], "Sara")

    def test_update_marks(self):
        add_student("3", "Ahmed", 70)
        self.assertEqual(update_marks("3", 85), "Marks updated")

    def test_delete_student(self):
        add_student("4", "Zara", 60)
        self.assertEqual(delete_student("4"), "Student deleted")

if __name__ == "__main__":
    unittest.main()