# Interior Design Budget Estimator

def separator():
    print("-" * 40)

print("🏠 Interior Design Budget Estimator")
separator()

# Default values (in ₹)
defaults = {
    "area": 1000,               # in sq.ft
    "cost_per_sqft": 1500,
    "furniture": 200000,
    "decor": 100000,
    "labor": 50000
}

# Input helper with default fallback
def get_input(prompt, default):
    try:
        value = input(f"{prompt} [Default: {default}]: ").strip()
        return float(value) if value else default
    except ValueError:
        print("Invalid input. Using default.")
        return default

# Collect user inputs
area = get_input("Enter total area (sq.ft)", defaults["area"])
cost_per_sqft = get_input("Enter cost per sq.ft (₹)", defaults["cost_per_sqft"])
furniture = get_input("Enter furniture cost (₹)", defaults["furniture"])
decor = get_input("Enter décor cost (₹)", defaults["decor"])
labor = get_input("Enter labor cost (₹)", defaults["labor"])

# Calculations
construction_cost = area * cost_per_sqft
total_budget = construction_cost + furniture + decor + labor

# Output
print("\n📊 Budget Breakdown")
separator()
print(f"{'Construction Cost:':<25} ₹{construction_cost:,.2f}")
print(f"{'Furniture:':<25} ₹{furniture:,.2f}")
print(f"{'Décor:':<25} ₹{decor:,.2f}")
print(f"{'Labor:':<25} ₹{labor:,.2f}")
separator()
print(f"{'Total Estimated Budget:':<25} ₹{total_budget:,.2f}")
separator()
