class Config:

    # Input Files
    ATTENDANCE_PATH = "data/raw/attendance.csv"
    EMPLOYEE_PATH = "data/raw/employees.csv"

    # Output Paths
    DEPARTMENT_SUMMARY_PATH = "output/department_summary"
    ATTENDANCE_PERCENTAGE_PATH = "output/attendance_percentage"
    TOP_EMPLOYEES_PATH = "output/top_employees"
    INVALID_MAPPINGS_PATH = "output/invalid_mappings"
    DAILY_REPORTS_PATH = "output/daily_reports"

    # Log File
    LOG_FILE = "logs/pipeline.log"

    # App name
    APP_NAME = "employeeAttendance"