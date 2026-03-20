from data_access.orm.db import init_db, SessionLocal

from data_access.repositories.employee_repository import EmployeeRepository
from data_access.repositories.timeentry_repository import TimeEntryRepository
from data_access.repositories.payslip_repository import PayslipRepository

from business.services.payroll_service import PayrollService
from business.services.report_service import ReportService

from presentation.controllers.payroll_controller import PayrollController
from presentation.controllers.report_controller import ReportController


def main():

    init_db()

    session = SessionLocal()

    employee_repo = EmployeeRepository(session)
    timeentry_repo = TimeEntryRepository(session)
    payslip_repo = PayslipRepository(session)

    payroll_service = PayrollService(
        employee_repo,
        timeentry_repo,
        payslip_repo,
        session
    )

    report_service = ReportService()

    payroll_controller = PayrollController(payroll_service)
    report_controller = ReportController(report_service)

    payroll_controller.run()


if __name__ == "__main__":
    main()