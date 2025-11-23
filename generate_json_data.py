"""
Generate 100 Employee Sample Data
Creates a realistic JSON file with employee information
"""

import json
import random
from datetime import datetime, timedelta

# Sample data pools
first_names = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Barbara", "David", "Elizabeth", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
    "Kenneth", "Dorothy", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa",
    "Edward", "Deborah", "Ronald", "Stephanie", "Timothy", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Shirley", "Eric", "Angela", "Jonathan", "Helen", "Stephen", "Anna",
    "Larry", "Brenda", "Justin", "Pamela", "Scott", "Nicole", "Brandon", "Emma",
    "Benjamin", "Samantha", "Samuel", "Katherine", "Raymond", "Christine", "Gregory", "Debra",
    "Frank", "Rachel", "Alexander", "Catherine", "Patrick", "Carolyn", "Raymond", "Janet"
]

last_names = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
    "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young",
    "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
    "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
    "Cruz", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy",
    "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper", "Peterson", "Bailey",
    "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson",
    "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza",
    "Ruiz", "Hughes", "Price", "Alvarez", "Castillo", "Sanders", "Patel", "Myers"
]

departments = [
    "Engineering", "Sales", "Marketing", "Human Resources",
    "Finance", "Operations", "Customer Support", "Product Management",
    "Data Science", "Quality Assurance", "Legal", "IT"
]

grades = ["Junior", "Mid-Level", "Senior", "Lead", "Principal", "Manager", "Director"]


def random_date(start_year=2015, end_year=2024):
    """Generate a random date between start_year and end_year"""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randint(0, days_between)
    random_date = start_date + timedelta(days=random_days)
    return random_date.strftime("%Y-%m-%d")


def generate_employee(emp_id):
    """Generate a single employee record"""
    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    return {
        "id": emp_id,
        "name": f"{first_name} {last_name}",
        "department": random.choice(departments),
        "grade": random.choice(grades),
        "joining_date": random_date()
    }


# Generate 100 employees
employees = [generate_employee(i + 1) for i in range(100)]

# Create the final data structure
employee_data = {
    "total_count": 100,
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "employees": employees
}

# Save to JSON file
output_file = "employees_data.json"
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(employee_data, f, indent=2, ensure_ascii=False)

print(f"✅ Generated {len(employees)} employee records")
print(f"📁 Saved to: {output_file}")
print(f"\n📊 Statistics:")
print(f"   Departments: {len(set(e['department'] for e in employees))}")
print(f"   Grades: {len(set(e['grade'] for e in employees))}")
print(f"   Date range: {min(e['joining_date'] for e in employees)} to {max(e['joining_date'] for e in employees)}")

# Display first 3 employees as sample
print(f"\n📝 Sample data (first 3 employees):")
print(json.dumps(employees[:3], indent=2))

# Also create a simple array version (without metadata)
simple_output = "employees.json"
with open(simple_output, 'w', encoding='utf-8') as f:
    json.dump(employees, f, indent=2, ensure_ascii=False)

print(f"\n✅ Also saved simple array version to: {simple_output}")
print("\nYou can now use either file for your TOON examples!")