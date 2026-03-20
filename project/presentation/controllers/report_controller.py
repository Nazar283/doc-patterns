class ReportController:

    def __init__(self, report_service):

        self.report_service = report_service

    def submit_report(self, employee_id, project_id):

        report_id = self.report_service.submit_report(
            employee_id,
            project_id
        )

        print("Report submitted:", report_id)

        return report_id


    def approve_report(self, report_id):

        self.report_service.approve_report(report_id)

        print("Report approved:", report_id)


    def reject_report(self, report_id):

        self.report_service.reject_report(report_id)

        print("Report rejected:", report_id)