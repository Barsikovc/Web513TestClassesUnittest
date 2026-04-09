import unittest

from appEmployee.classes.ClassEmployee import Employee


class TestEmployee(unittest.TestCase):
    def setUp(self):
        self.employee_cls = Employee
        self.employee_obj = Employee('test', 'testov', 'test_phone')

    def test_01_get_employee_list(self):
        self.assertEqual(len(self.employee_cls.get_employee_list()), 1)

    def test_02_name(self):
        self.assertEqual(self.employee_obj.name, 'test')

    def test_03_surname(self):
        self.assertEqual(self.employee_obj.surname, 'testov')

    def test_04_phone(self):
        self.assertEqual(self.employee_obj.phone, 'test_phone')

    def test_05_surname_setter(self):
        self.employee_obj.surname = 'test_setter'
        self.assertEqual(self.employee_obj.surname, 'test_setter')
        self.employee_obj.surname = '   '
        self.assertEqual(self.employee_obj.surname, 'test_setter')
        self.employee_obj.surname = 3
        self.assertEqual(self.employee_obj.surname, 'test_setter')

    def test_06_obtain_salary(self):
        self.assertEqual(self.employee_obj.obtain_salary(50000), 'Работник test testov, получил зарплату 50000')

    def test_07_display_employees_data(self):
        self.assertEqual(Employee.display_employees_data(), True)
        Employee.get_employee_list().clear()
        self.assertEqual(Employee.display_employees_data(), False)

    def test_08_fire_employee(self):
        self.assertEqual(self.employee_cls.fire_employee(self.employee_obj), 'Сотрудник: test testov был уволен')
        self.assertEqual(self.employee_cls.fire_employee(self.employee_obj),
                         'Сотрудник: test testov не числится в организации')
        self.assertEqual(self.employee_cls.fire_employee('test_str_data'), 'А это точно сотрудник (Employee)??')
