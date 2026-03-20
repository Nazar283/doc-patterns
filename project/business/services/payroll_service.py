from data_access.orm.models import Employee, TimeEntry, Project, Payslip
from data_access.csv_loader.csv_reader import CSVReader


class PayrollService:

    def __init__(self, employee_repo, timeentry_repo, payslip_repo, session):

        self.employee_repo = employee_repo
        self.timeentry_repo = timeentry_repo
        self.payslip_repo = payslip_repo
        self.session = session

    def load_messages_from_csv(self, path):

        reader = CSVReader()

        rows = reader.load(path)

        employees_cache = {}

        for row in rows:

            employee_name = row["employee"]

            # якщо працівника ще немає
            if employee_name not in employees_cache:

                employee = Employee(
                    fullName=employee_name,
                    roleLevel="L1",
                    taxCode="UA"
                )

                self.employee_repo.save(employee)

                employees_cache[employee_name] = employee

            employee = employees_cache[employee_name]

            # створюємо запис часу
            entry = TimeEntry(
                employeeId=employee.empId,
                projectId=row["project"],
                date=row["date"],
                hoursLogged=row["hours"],
                isOvertime=row["overtime"]
            )

            self.timeentry_repo.save(entry)

        print("CSV data loaded to database")

    def process_payroll(self):

        employees = self.employee_repo.get_all()

        for employee in employees:

            entries = self.timeentry_repo.get_by_employee(employee.empId)

            base_salary = 0
            overtime_pay = 0

            for entry in entries:

                if entry.isOvertime:

                    overtime_pay += entry.hoursLogged * 25

                else:

                    base_salary += entry.hoursLogged * 15

            gross = base_salary + overtime_pay

            tax = gross * 0.18

            net = gross - tax

            payslip = Payslip(
                employeeId=employee.empId,
                grossPay=gross,
                netPay=net,
                totalTaxes=tax
            )

            self.payslip_repo.save(payslip)

        print("Payroll processed successfully")