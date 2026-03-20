class ReportService:

    def __init__(self):

        self.reports = {}

    def submit_report(self, employee_id, project_id):

        report_id = f"{employee_id}-{project_id}"

        self.reports[report_id] = {
            "employee": employee_id,
            "project": project_id,
            "status": "PENDING"
        }

        return report_id


    def approve_report(self, report_id):

        if report_id in self.reports:

            self.reports[report_id]["status"] = "APPROVED"


    def reject_report(self, report_id):

        if report_id in self.reports:

            self.reports[report_id]["status"] = "REJECTED"