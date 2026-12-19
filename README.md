# Travel Plan Calculator

A simple Python OOP CLI program using a `TravelPlan` class to store travel details and automatically calculate the number of buses required based on the number of travellers.

## Features

- Default travel plan (`PlanCode: 1001`, `Place: Surat`, `Travellers: 5`, `Buses: 1`).
- Interactive option to enter a new travel plan.
- Automatic bus calculation rules:
  - `<= 20` travellers → **1 bus**
  - `21 – 40` travellers → **2 buses**
  - `> 40` travellers → **3 buses**
- Basic input validation for invalid numbers and menu choices.

## Project Structure

```text
travel_plan/
├── travel_plan.py   # TravelPlan class and CLI entrypoint
├── .gitignore       # Git ignore rules
└── README.md        # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher (no external packages required)

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/travel_plan.git
   cd travel_plan
   ```

2. Run the program:
   ```bash
   python travel_plan.py
   ```

3. Choose an option:
   - Enter `1` to create a new travel plan (PlanCode, Place, Number of Travellers).
   - Enter `2` to display the default travel plan.

### Example Output (Default Plan)

```text
Enter 1 for new plan, 2 for default plan: 2
Your TravelPlan PlanCode is: 1001
Your TravelPlan Place is: Surat
Your TravelPlan Number of Travellers is: 5
Your TravelPlan Number of Buses is: 1
```

## Fixes Applied

- Fixed attribute mismatch `self.Plancode` vs `self.PlanCode` so entered plan codes display properly.
- Fixed `AttributeError` typos in `calculate()`: `self.Number_of_Travelleravellers` and `self.travellers` now consistently reference `self.number_of_travellers`.
- Fixed `self.busse = 3` so it properly updates `self.number_of_buses = 3` when travellers exceed 40.
- Cleaned up method/attribute spelling (`newpaln` → `new_plan`, `calculet` → `calculate`, `Number_of_busse` → `number_of_buses`) and added `ValueError` / menu choice validation.
- Removed the redundant manual bus count prompt since `calculate()` computes the bus count automatically.
