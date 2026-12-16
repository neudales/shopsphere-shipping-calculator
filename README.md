# ShopSphere Shipping Fee Calculator

A lightweight Python CLI application representing ShopSphere's parcel shipping fee calculation for deliveries to **ShopSphere HQ**.

## Pricing & Validation Rules
- **Fixed Destination:** HQ
- **Minimum Weight:** 1 kg (whole numbers only; decimals, zero, negative, and non-numeric inputs are rejected)
- **Shipping Rate:** RM 5 base fee for the first 1 kg + RM 2 for each additional kg

## Project Structure
- `src/calculate.py` - Core validation, shipping fee calculation, and CLI prompt
- `tests/test_calculate.py` - Automated unit tests (`unittest`)

## How to Run
Run the calculator:
python src/calculate.py

Run automated tests:
python -m unittest discover -v
