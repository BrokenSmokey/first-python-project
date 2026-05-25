print("General Fuel Blend Calculator")
print("For calculation only. Verify fuel compatibility, tuning, legality, and safety before use.\n")

fuels = {
    "91 pump gas": {"octane": 91, "ethanol": 10, "methanol": 0},
    "93 pump gas": {"octane": 93, "ethanol": 10, "methanol": 0},
    "100 race gas": {"octane": 100, "ethanol": 0, "methanol": 0},
    "110 race gas": {"octane": 110, "ethanol": 0, "methanol": 0},
    "e85": {"octane": 105, "ethanol": 85, "methanol": 0},
    "e98": {"octane": 108, "ethanol": 98, "methanol": 0},
    "ethanol": {"octane": 109, "ethanol": 100, "methanol": 0},
    "methanol": {"octane": 110, "ethanol": 0, "methanol": 100},
    "avgas 100ll": {"octane": 100, "ethanol": 0, "methanol": 0},
    "jet-a": {"octane": None, "ethanol": 0, "methanol": 0},
}

def choose_fuel(label):
    print(f"\n{label}")
    for fuel in fuels:
        print("-", fuel)
    print("- custom")

    choice = input("Fuel type: ").lower().strip()

    if choice == "custom":
        octane = float(input("Octane rating: "))
        ethanol = float(input("Ethanol %: "))
        methanol = float(input("Methanol %: "))
        return {"name": "custom", "octane": octane, "ethanol": ethanol, "methanol": methanol}

    if choice not in fuels:
        print("Fuel not found. Restart and choose from the list.")
        exit()

    fuel = fuels[choice].copy()
    fuel["name"] = choice
    return fuel

tank_size = float(input("1. Vehicle tank size in gallons: "))
fuel_percent = float(input("2. Current fuel level % of full tank (0-100): "))

if fuel_percent < 0 or fuel_percent > 100:
    print("Fuel level must be between 0 and 100%.")
    exit()

current_gallons = tank_size * (fuel_percent / 100)
space_left = tank_size - current_gallons

current_fuel = choose_fuel("3. What fuel is currently in the tank?")
added_fuel = choose_fuel("4. What fuel are you adding?")

print("\n5. What is your goal?")
print("- octane")
print("- ethanol")
print("- methanol")
print("- alcohol")
print("- fill")

goal = input("Goal type: ").lower().strip()

def solve_blend(current_value, added_value, target_value):
    denominator = added_value - target_value

    if denominator == 0:
        return None

    gallons_needed = current_gallons * (target_value - current_value) / denominator
    return gallons_needed

def final_value(current_value, added_value, added_gallons):
    final_gallons = current_gallons + added_gallons
    return ((current_gallons * current_value) + (added_gallons * added_value)) / final_gallons

if goal == "fill":
    added_gallons = space_left

elif goal == "octane":
    if current_fuel["octane"] is None or added_fuel["octane"] is None:
        print("Octane calculation is not available for one of these fuels.")
        exit()

    target = float(input("Target final octane: "))
    added_gallons = solve_blend(current_fuel["octane"], added_fuel["octane"], target)

elif goal == "ethanol":
    target = float(input("Target final ethanol %: "))
    added_gallons = solve_blend(current_fuel["ethanol"], added_fuel["ethanol"], target)

elif goal == "methanol":
    target = float(input("Target final methanol %: "))
    added_gallons = solve_blend(current_fuel["methanol"], added_fuel["methanol"], target)

elif goal == "alcohol":
    current_alcohol = current_fuel["ethanol"] + current_fuel["methanol"]
    added_alcohol = added_fuel["ethanol"] + added_fuel["methanol"]
    target = float(input("Target final total alcohol %: "))
    added_gallons = solve_blend(current_alcohol, added_alcohol, target)

else:
    print("Unknown goal.")
    exit()

if added_gallons is None:
    print("That target is not possible with this fuel combination.")
    exit()

if added_gallons < 0:
    print("That target cannot be reached by adding this fuel.")
    exit()

if added_gallons > space_left:
    print(f"Not enough tank space. You need {round(added_gallons, 2)} gallons, but only have {round(space_left, 2)} gallons available.")
    exit()

final_gallons = current_gallons + added_gallons

final_ethanol = final_value(current_fuel["ethanol"], added_fuel["ethanol"], added_gallons)
final_methanol = final_value(current_fuel["methanol"], added_fuel["methanol"], added_gallons)
final_alcohol = final_ethanol + final_methanol

if current_fuel["octane"] is not None and added_fuel["octane"] is not None:
    final_octane = final_value(current_fuel["octane"], added_fuel["octane"], added_gallons)
else:
    final_octane = None

print("\n========== RESULTS ==========")
print(f"Current fuel amount: {round(current_gallons, 2)} gallons")
print(f"Tank space available: {round(space_left, 2)} gallons")
print(f"Add: {round(added_gallons, 2)} gallons of {added_fuel['name']}")
print(f"Final fuel level: {round(final_gallons, 2)} gallons")

if final_octane is not None:
    print(f"Estimated final octane: {round(final_octane, 2)}")

print(f"Final ethanol %: {round(final_ethanol, 2)}")
print(f"Final methanol %: {round(final_methanol, 2)}")
print(f"Final total alcohol %: {round(final_alcohol, 2)}")

if added_fuel["name"] == "jet-a":
    print("\nWARNING: Jet-A is kerosene/turbine fuel, not gasoline-engine fuel.")

if added_fuel["name"] == "methanol":
    print("\nWARNING: Methanol requires compatible fuel system parts and tuning.")

if added_fuel["name"] == "avgas 100ll":
    print("\nWARNING: 100LL avgas contains lead and may damage emissions equipment/O2 sensors.")