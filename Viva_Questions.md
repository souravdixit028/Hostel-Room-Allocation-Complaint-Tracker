# Viva Questions and Short Answers

1. **What is the objective of this project?**  
   To manage hostel student-room allocation and record complaints with status and priority.

2. **Why did you use a menu-driven program?**  
   It allows users to select an operation repeatedly without restarting the application.

3. **Why are CSV and JSON used?**  
   CSV stores tabular student/complaint records; JSON stores room data with occupant lists.

4. **What is encapsulation in this project?**  
   Student data is stored in underscore-prefixed attributes and exposed through properties.

5. **Where is inheritance used?**  
   `UGStudent` inherits from `Student`, and `UrgentComplaint` inherits from `Complaint`.

6. **What is polymorphism here?**  
   Child classes override methods such as `role()` and `response_sla()`.

7. **Why are custom exceptions useful?**  
   They make errors such as a full room or unknown roll number easier to identify and handle.

8. **Where is recursion used?**  
   `recursive_count()` counts matching complaint records by calling itself on the remaining list.

9. **Why use Pandas?**  
   Pandas loads CSV data, cleans missing/duplicate values, filters rows and groups complaints.

10. **Why use NumPy?**  
    NumPy calculates mean, median and standard deviation for resolution time.

11. **What charts are generated?**  
    Category bar chart, monthly trend line chart, block pie chart and resolution-time histogram.

12. **What is a lambda function used for?**  
    It provides a compact sort key for ordering complaints by priority and date.

13. **How does complaint status work?**  
    A complaint can be Open, In-Progress or Resolved.

14. **What is the limitation of the current version?**  
    It is a local command-line prototype; a production system would need authentication, a database and role-based access.
