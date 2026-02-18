# ps1c.py
# Part C: Use bisection search to find savings rate for down payment in 36 months
"""spandana
    deekshitha
    spandana
    santosh
    vikram
    abhilesh
    viveka"""

TOTAL_COST = 1000000
DOWN_PAYMENT = 0.25 * TOTAL_COST
ANNUAL_RETURN = 0.04
MONTHLY_RETURN = ANNUAL_RETURN / 12
SEMI_ANNUAL_RAISE = 0.07
TARGET_SAVINGS = DOWN_PAYMENT - 100  # Within $100 accuracy (249900)


starting_salary = float(input("Enter the starting salary: "))

# Helper function to simulate savings over 36 months
def simulate_savings(portion_saved, starting_salary):
    annual_salary = starting_salary
    monthly_salary = annual_salary / 12
    monthly_saved = monthly_salary * portion_saved
    current_savings = 0.0
    
    for month in range(36):
        # Apply semi-annual raise
        if month % 6 == 0 and month > 0:
            annual_salary *= (1 + SEMI_ANNUAL_RAISE)
            monthly_salary = annual_salary / 12
            monthly_saved = monthly_salary * portion_saved
        
        # Apply monthly investment return
        current_savings += current_savings * MONTHLY_RETURN
        # Add monthly savings
        current_savings += monthly_saved
    
    return current_savings

# Bisection search for minimal portion_saved
low = 0.0
high = 1.0
steps = 0
epsilon = 1e-6

while high - low > epsilon:
    mid = (low + high) / 2
    savings = simulate_savings(mid, starting_salary)
    if savings >= TARGET_SAVINGS:
        high = mid  # Try lower rate
    else:
        low = mid  # Need higher rate
    steps += 1


final_savings = simulate_savings(high, starting_salary)
if final_savings >= TARGET_SAVINGS:
    print("Best savings rate:", round(high, 4))
    print("Steps in bisection search:", steps)
else:
    print("It is not possible to pay the down payment in three years.")