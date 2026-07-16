import sys

def calculate_margins():
    # --- LOGISTICAL INPUTS ---
    avg_basket = 25.00
    driver_drop_fee = 4.00
    daily_driver_flat_fee = 25.00
    expected_daily_deliveries = 30
    operating_days_per_week = 6

    # --- PLATFORM COMMISSIONS ---
    platforms = {
        "Just Eat": {"pct": 14.0, "type": "percentage"},
        "Deliveroo": {"pct": 15.0, "type": "percentage"},
        "Uber Eats": {"pct": 13.0, "type": "percentage"},
        "Foodhub": {"pct": 3.0, "type": "fixed_sub", "weekly_sub": 12.00}
    }

    # --- ZONE PRICING ---
    zones = {
        "DD4 (Local)": 4.00,
        "DD1 (City)": 4.50,
        "DD3 (North)": 4.00,
        "DD5 (Broughty)": 5.99,
        "DD2 (West End)": 4.99,
        "DD6 (Bridge)": 6.99
    }

    # --- CALCULATE LOGISTICAL COSTS ---
    overhead_per_order = daily_driver_flat_fee / expected_daily_deliveries
    base_cost = driver_drop_fee + overhead_per_order
    
    total_weekly_deliveries = expected_daily_deliveries * operating_days_per_week
    foodhub_sub_per_order = platforms["Foodhub"]["weekly_sub"] / total_weekly_deliveries

    print("=" * 80)
    print(f"DELIVERY MARGIN CALCULATOR (Assumed Food Order Value: £{avg_basket:.2f})")
    print(f"Base Logistics Cost Per Order: £{base_cost:.2f}")
    print("=" * 80)
    print(f"{'Zone':<15} | {'Fee Charged':<12} | {'Just Eat':<12} | {'Deliveroo':<12} | {'Uber Eats':<12} | {'Foodhub'}")
    print("-" * 80)

    for zone, fee in zones.items():
        margins = {}
        for name, config in platforms.items():
            if config["type"] == "percentage":
                tax = fee * (config["pct"] / 100)
                margin = fee - base_cost - tax
            else:
                tax = fee * (config["pct"] / 100)
                margin = fee - base_cost - foodhub_sub_per_order - tax
            
            # Convert margin to effective commission
            loss = margin * -1
            effective_commission = config["pct"] + ((loss / avg_basket) * 100)
            margins[name] = effective_commission

        print(f"{zone:<15} | £{fee:<11.2f} | "
              f"{margins['Just Eat']:>10.1f}% | "
              f"{margins['Deliveroo']:>10.1f}% | "
              f"{margins['Uber Eats']:>10.1f}% | "
              f"{margins['Foodhub']:>10.1f}%")
        
    print("=" * 80)
    print("Percentages show the true tax on your food revenue. Lower is better.")

if __name__ == "__main__":
    calculate_margins()
