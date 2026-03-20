from sqlalchemy import Column, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
import uuid


Base = declarative_base()


def generate_uuid():
    return str(uuid.uuid4())


class Employee(Base):

    __tablename__ = "employees"

    empId = Column(String, primary_key=True, default=generate_uuid)
    fullName = Column(String)
    roleLevel = Column(String)
    taxCode = Column(String)

    time_entries = relationship("TimeEntry", back_populates="employee")

    payslips = relationship("Payslip", back_populates="employee")


class Project(Base):

    __tablename__ = "projects"

    projectId = Column(String, primary_key=True)
    name = Column(String)
    budgetAllocated = Column(Float)
    status = Column(String)


class TimeEntry(Base):

    __tablename__ = "time_entries"

    entryId = Column(String, primary_key=True, default=generate_uuid)

    employeeId = Column(String, ForeignKey("employees.empId"))
    projectId = Column(String, ForeignKey("projects.projectId"))

    date = Column(Date)
    hoursLogged = Column(Float)
    isOvertime = Column(Boolean)

    employee = relationship("Employee", back_populates="time_entries")


class Payslip(Base):

    __tablename__ = "payslips"

    slipId = Column(String, primary_key=True, default=generate_uuid)

    employeeId = Column(String, ForeignKey("employees.empId"))

    grossPay = Column(Float)
    netPay = Column(Float)
    totalTaxes = Column(Float)

    employee = relationship("Employee", back_populates="payslips")

    compensation_items = relationship("CompensationItem", back_populates="payslip")


class CompensationItem(Base):

    __tablename__ = "compensation_items"

    itemId = Column(String, primary_key=True, default=generate_uuid)

    payslipId = Column(String, ForeignKey("payslips.slipId"))

    amount = Column(Float)
    isTaxable = Column(Boolean)

    type = Column(String)

    payslip = relationship("Payslip", back_populates="compensation_items")

    __mapper_args__ = {
        "polymorphic_identity": "compensation_item",
        "polymorphic_on": type
    }

    def calculateValue(self):
        raise NotImplementedError()


class BaseSalary(CompensationItem):

    __tablename__ = "base_salary"

    itemId = Column(String, ForeignKey("compensation_items.itemId"), primary_key=True)

    hourlyRate = Column(Float)
    normalHours = Column(Float)

    __mapper_args__ = {
        "polymorphic_identity": "base_salary"
    }

    def calculateValue(self):

        return self.hourlyRate * self.normalHours


class OvertimePay(CompensationItem):

    __tablename__ = "overtime_pay"

    itemId = Column(String, ForeignKey("compensation_items.itemId"), primary_key=True)

    premiumRate = Column(Float)
    extraHours = Column(Float)

    __mapper_args__ = {
        "polymorphic_identity": "overtime"
    }

    def calculateValue(self):

        return self.premiumRate * self.extraHours


class PerformanceBonus(CompensationItem):

    __tablename__ = "performance_bonus"

    itemId = Column(String, ForeignKey("compensation_items.itemId"), primary_key=True)

    kpiScore = Column(Float)
    targetBonus = Column(Float)

    __mapper_args__ = {
        "polymorphic_identity": "bonus"
    }

    def calculateValue(self):

        return self.kpiScore * self.targetBonus