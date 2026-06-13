# Project 14: Neuro-Community Aid
# Logic for fair distribution of community resources

def main():
    print("--- Neuro-Community Aid v1.0 ---")
    total_supplies = int(input("Total aid units available: "))
    families = int(input("Number of families in need: "))
    
    per_family = total_supplies // families
    remainder = total_supplies % families
    
    print(f"\nDistribution Plan:")
    print(f"- Each family receives: {per_family} units")
    print(f"- Units left for reserve: {remainder}")
    print("Logic: Ensuring zero waste and absolute fairness.")