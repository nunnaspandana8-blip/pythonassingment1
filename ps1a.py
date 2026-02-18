# ps1a.py
# Part A: Calculate months to save for down payment without raises
"""spandana
    deekshitha
    spandana
    santosh
    vikram
    abhilesh
    viveka"""
# Get user inputs
annual_salary = float(input("Enter annual salary: "))
portion_saved = float(input("Enter the percent of salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of dream home: "))

# Calculate down payment and monthly values
down_payment = 0.25 * total_cost
monthly_salary = annual_salary / 12
monthly_saved = monthly_salary * portion_saved
annual_return = 0.04
monthly_return = annual_return / 12

# Initialize savings and months
current_savings = 0.0
months = 0


while current_savings < down_payment:
    # Apply monthly investment return
    current_savings += current_savings * monthly_return
   #add montky savings
    current_savings += monthly_saved
    # Increment months
    months += 1

print("Number of months:", months)