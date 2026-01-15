# day1.py - The start of our HR Truth Bot
import os

print("🚀 Project Lock-In: HR Truth Bot Initialized!")
print("=" * 50)

# Check key setup
print(f"1. Python is ready.")
print(f"2. Virtual environment 'venv' is active: {'venv' in os.getcwd() or 'VIRTUAL_ENV' in os.environ}")

# Simple demonstration of a project-related concept
sample_hr_policy = "Employees are granted 15 days of paid vacation per year."
print(f"3. Sample HR Policy Loaded: '{sample_hr_policy}'")

print("=" * 50)
print("✅ Day 1 Complete. Foundation is set.")
print("Next: We will learn to load real HR documents.")