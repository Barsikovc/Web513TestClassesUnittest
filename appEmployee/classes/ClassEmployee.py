class Employee:
    __employee_list = []

    def __init__(self, name, surname, phone):
        self.__name = name
        self.__surname = surname
        self.__phone = phone
        Employee.__employee_list.append(self)

    @classmethod
    def get_employee_list(cls):
        return cls.__employee_list

    @property
    def name(self):
        return self.__name

    @property
    def surname(self):
        return self.__surname

    @property
    def phone(self):
        return self.__phone

    @surname.setter
    def surname(self, surname):
        if isinstance(surname, str) and len(surname.strip()) > 0:
            self.__surname = surname
        else:
            print(f'Ошибка ввода допустимы только непустые строки')

    def obtain_salary(self, salary):
        return f'Работник {self.name} {self.surname}, получил зарплату {salary}'

    @classmethod
    def display_employees_data(cls):
        if cls.__employee_list:
            for emp in cls.__employee_list:
                print(emp.name, emp.surname, emp.phone)
            return True
        print(f'У вас нет сотрудников')
        return False

    @classmethod
    def fire_employee(cls, emp_obj):
        if isinstance(emp_obj, cls):
            if emp_obj in cls.__employee_list:
                Employee.get_employee_list().remove(emp_obj)
                return f'Сотрудник: {emp_obj.name} {emp_obj.surname} был уволен'
            return f'Сотрудник: {emp_obj.name} {emp_obj.surname} не числится в организации'
        return f'А это точно сотрудник (Employee)??'
