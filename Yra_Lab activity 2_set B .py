# 1. Slicing & Methods
log_line = "ERROR 2024-10-06 14:35:01 Database connection failed"

# Extract log level and message using slicing and string methods
log_parts = log_line.split(" ", 3)  # split into 4 parts max: level, date, time, message
log_level = log_parts[0]            # "ERROR"
message = log_parts[3]              # "Database connection failed"

print("Log Level:", log_level)
print("Message:", message)


# 2. Formatting
summary = "[{}] -> {}".format(log_level, message)
print(summary)


# 3. Validation & Search: find_all_emails
def find_all_emails(text):
    words = text.split()            # split text into individual words
    emails = [word for word in words if "@" in word]  # find words that contain '@'
    return emails


# Example usage for #3
sample_text = "Please contact admin@mail.com or support@company.org for help."
print(find_all_emails(sample_text))  # ['admin@mail.com', 'support@company.org']


# 4. Complex Manipulation: convert_to_title_case
def convert_to_title_case(snake_case_text):
    words = snake_case_text.split("_")           # split by underscores
    title_case = " ".join(word.capitalize() for word in words)  # capitalize and join
    return title_case


# Example usage for #4
print(convert_to_title_case("customer_account_id"))   # "Customer Account Id"
print(convert_to_title_case("student_information_system"))  # "Student Information System"
