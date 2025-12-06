import csv
import math
import random
from datetime import datetime

# ----------------------------------------------------
# Paint Order
# I used AI to help generate a text file of color names and color values 
# 
#
# ----------- This is AI generated from Co-Pilot ----------

PAINT_FILE = r"C:\Users\kaele\OneDrive\Documents\Fall2025\ISYS110\ISYS110Project\paint.csv.csv"
# ----------- End of AI generated --------------------------------------# ----------------------------------------------------

OUTPUT_FOLDER = r"C:\Users\kaele\OneDrive\Documents\Fall2025\ISYS110\ISYS110Project\order.csv"

TAX_RATE = 0.06
PRIMER_COVERAGE = 250    # sqft per gallon
PAINT_COVERAGE = 350     # sqft per gallon
PRIMER_PRICE = 28.00
PAINT_PRICE = 42.00
# ----------------------------------------------------

# Read paint colors from CSV
def read_paint_colors(filename):
    colors = {}
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # CSV must contain: ColorName, Hex  (or RGB)
            colors[row["ColorName"]] = row["Hex"]
    return colors


# Display paint colors
def display_colors(colors):
    print("\nAvailable Paint Colors:")
    for i, name in enumerate(colors.keys(), start=1):
        print(f"{i}. {name}")


# Ask user to select a color
def select_color(colors):
    color_list = list(colors.keys())
    while True:
        try:
            choice = int(input("\nSelect a color by number: "))
            if 1 <= choice <= len(color_list):
                name = color_list[choice - 1]
                return name, colors[name]
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")


# Get customer information then generate random customer ID
def get_customer_info():
    print("\nEnter Customer Information:")
    first = input("First Name: ")
    last = input("Last Name: ")
    address = input("Address: ")
    email = input("Email: ")
    phone = input("Phone Number: ")

    # After entering info – generate ID
    customer_id = random.randint(10000, 99999)

    return {
        "first": first,
        "last": last,
        "address": address,
        "email": email,
        "phone": phone,
        "customer_id": customer_id
    }


# Room dimensions
def get_room_dimensions():
    print("\nEnter Room Dimensions:")
    length = float(input("Length (ft): "))
    width = float(input("Width (ft): "))
    sqft = length * width
    return length, width, sqft


# Calculate gallons needed
def calculate_gallons(sqft):
    primer_gal = math.ceil(sqft / PRIMER_COVERAGE)
    paint_gal = math.ceil(sqft / PAINT_COVERAGE)
    return primer_gal, paint_gal


# Calculate cost
def calculate_costs(primer_gal, paint_gal):
    primer_cost = primer_gal * PRIMER_PRICE
    paint_cost = paint_gal * PAINT_PRICE
    subtotal = primer_cost + paint_cost
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    return primer_cost, paint_cost, subtotal, tax, total


# Write order summary to file
def write_order_file(customer, date_str, order_text):
    filename = f"{customer['last']}-{date_str}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(order_text)
    return filename


# ----------------------------------------------------
# ----------------------------------------------------
def main():
    # Load paint colors
    colors = read_paint_colors(PAINT_FILE)

    # User selects color
    display_colors(colors)
    color_name, color_value = select_color(colors)

    # Customer info + random ID
    customer = get_customer_info()

    # Room dimensions
    length, width, sqft = get_room_dimensions()

    # Calculations
    primer_gal, paint_gal = calculate_gallons(sqft)
    primer_cost, paint_cost, subtotal, tax, total = calculate_costs(primer_gal, paint_gal)

    # Date for filename
    date_str = datetime.now().strftime("%m-%d-%Y")

    # Create order summary
    order_info = f"""
==================== PAINT ORDER SUMMARY ====================

Customer Information:
Name: {customer['first']} {customer['last']}
Customer ID: {customer['customer_id']}
Address: {customer['address']}
Email: {customer['email']}
Phone: {customer['phone']}

Paint Selection:
Selected Color: {color_name}
Color Hex/RGB: {color_value}

Room Details:
Length: {length} ft
Width: {width} ft
Total Square Footage: {sqft} sq ft

Materials Needed:
Primer Gallons: {primer_gal}
Paint Gallons:  {paint_gal}

Cost Breakdown:
Primer Cost: ${primer_cost:.2f}
Paint Cost:  ${paint_cost:.2f}
Subtotal:    ${subtotal:.2f}
Tax:         ${tax:.2f}
Total Cost:  ${total:.2f}

Order Date: {date_str}

==============================================================
"""

    # Display summary
    print(order_info)

    # Save to file
    filename = write_order_file(customer, date_str, order_info)
    print(f"Order saved to: {filename}")


# Run program
if __name__ == "__main__":
    main()