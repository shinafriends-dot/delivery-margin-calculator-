# 🍔 Delivery Margin Calculator

A logistics calculator for self-delivery restaurant operators to uncover the true cost of aggregator platforms. 

## The Problem
Aggregators like Deliveroo, Uber Eats, and Just Eat advertise a "headline" commission rate (e.g., 14% or 15%) for restaurants that use their own drivers. However, this percentage is an illusion. 

Because the restaurant pays the driver's flat drop fee and fuel overhead out of the delivery fee charged to the customer, any shortfall must be absorbed by the restaurant's food margin. This script calculates the **Effective Commission Rate**—the true percentage of your food revenue you are surrendering to the platform after logistical losses are factored in.

## What This Script Does
* Calculates the base logistical cost per order (Driver Drop Fee + Fuel Overhead).
* Compares the net delivery margins across Just Eat, Deliveroo, Uber Eats, and Foodhub simultaneously.
* Converts flat cash losses on local deliveries into an Effective Commission percentage.
* Accounts for Foodhub's unique 0% commission + fixed weekly subscription model.

## How to Use
1. Download `delivery_calculator.py`.
2. Open the file in any text editor to adjust your logistical inputs (driver fees, average basket size, daily order volume).
3. Adjust the platform commission rates to match your specific contracts.
4. Run the script in your terminal:
   `python delivery_calculator.py`

Stop guessing your margins. Price your distance correctly.
