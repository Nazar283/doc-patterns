class IPayslipRepository:

    def save(self, payslip):
        raise NotImplementedError

    def get_by_employee(self, emp_id):
        raise NotImplementedError