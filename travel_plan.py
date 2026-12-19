class TravelPlan:
    def __init__(self):
        self.plan_code = 1001
        self.place = "Surat"
        self.number_of_travellers = 5
        self.number_of_buses = 1

    def new_plan(self):
        self.plan_code = input("Enter TravelPlan PlanCode: ").strip()
        self.place = input("Enter TravelPlan Place: ").strip()
        self.number_of_travellers = int(input("Enter Number of Travellers: "))
        if self.number_of_travellers < 0:
            raise ValueError("Number of travellers cannot be negative.")
        self.calculate()

    def calculate(self):
        if self.number_of_travellers <= 20:
            self.number_of_buses = 1
        elif self.number_of_travellers <= 40:
            self.number_of_buses = 2
        else:
            self.number_of_buses = 3

    def display(self):
        print(f"Your TravelPlan PlanCode is: {self.plan_code}")
        print(f"Your TravelPlan Place is: {self.place}")
        print(f"Your TravelPlan Number of Travellers is: {self.number_of_travellers}")
        print(f"Your TravelPlan Number of Buses is: {self.number_of_buses}")


if __name__ == "__main__":
    my_travel_plan = TravelPlan()

    try:
        ans = int(input("Enter 1 for new plan, 2 for default plan: "))
        if ans == 1:
            my_travel_plan.new_plan()
            my_travel_plan.display()
        elif ans == 2:
            my_travel_plan.display()
        else:
            print("Invalid choice. Please enter 1 or 2.")
    except ValueError as err:
        print(f"Invalid input: {err}")
