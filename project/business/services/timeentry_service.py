from data_access.orm.models import TimeEntry


class TimeEntryService:

    def __init__(self, timeentry_repo):

        self.timeentry_repo = timeentry_repo


    def create_time_entry(self, employee_id, project_id, date, hours, overtime):

        entry = TimeEntry(
            employeeId=employee_id,
            projectId=project_id,
            date=date,
            hoursLogged=hours,
            isOvertime=overtime
        )

        self.timeentry_repo.save(entry)

        return entry