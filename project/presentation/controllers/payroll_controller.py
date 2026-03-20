class PayrollController:

    def __init__(self, payroll_service):

        self.payroll_service = payroll_service

    def run(self):

        print("Loading CSV data...")

        self.payroll_service.load_messages_from_csv("data/messages.csv")

        print("Processing payroll...")

        self.payroll_service.process_payroll()

        print("Done.")