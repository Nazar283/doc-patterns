from data_access.interfaces.timeentry_repository_interface import ITimeEntryRepository
from data_access.orm.models import TimeEntry


class TimeEntryRepository(ITimeEntryRepository):

    def __init__(self, session):
        self.session = session

    def save(self, entry):

        self.session.add(entry)
        self.session.commit()

        return entry

    def get_by_employee(self, emp_id):

        return (
            self.session
            .query(TimeEntry)
            .filter_by(employeeId=emp_id)
            .all()
        )