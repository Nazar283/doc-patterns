from data_access.interfaces.employee_repository_interface import IEmployeeRepository
from data_access.orm.models import Employee


class EmployeeRepository(IEmployeeRepository):

    def __init__(self, session):
        self.session = session

    def save(self, employee):

        self.session.add(employee)
        self.session.commit()

        return employee

    def get_by_id(self, emp_id):

        return (
            self.session
            .query(Employee)
            .filter_by(empId=emp_id)
            .first()
        )

    def get_all(self):

        return self.session.query(Employee).all()