class ITimeEntryRepository:

    def save(self, entry):
        raise NotImplementedError

    def get_by_employee(self, emp_id):
        raise NotImplementedError