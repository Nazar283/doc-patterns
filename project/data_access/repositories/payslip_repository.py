from data_access.interfaces.payslip_repository_interface import IPayslipRepository
from data_access.orm.models import Payslip


class PayslipRepository(IPayslipRepository):

    def __init__(self, session):
        self.session = session

    def save(self, payslip):

        self.session.add(payslip)
        self.session.commit()

        return payslip

    def get_by_employee(self, emp_id):

        return (
            self.session
            .query(Payslip)
            .filter_by(employeeId=emp_id)
            .all()
        )