class IEmployeeRepository:

    def save(self, employee):
        raise NotImplementedError

    def get_by_id(self, emp_id):
        raise NotImplementedError

    def get_all(self):
        raise NotImplementedError