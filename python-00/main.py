#!/usr/bin/env python3

"""
Helper file for Growing Code.

This file helps you test your exercises easily.
Just run: python3 main.py

How it works:
1. It searches for your exercise files inside its ex* subfolders(ex0,ex1, ...)
2. It loads the module from that path
3. It calls your function to test it
4. If there's an error, it tells you what went wrong

Project layout expected:

    .
    ├── ex0/
    │   └── ft_hello_garden.py
    ├── ex1/
    │   └── ft_garden_name.py
    ├── ex2/
    │   └── ft_plot_area.py
    ├── ex3/
    │   └── ft_harvest_total.py
    ├── ex4/
    │   └── ft_plant_age.py
    ├── ex5/
    │   └── ft_water_reminder.py
    ├── ex6/
    │   ├── ft_count_harvest_iterative.py
    │   └── ft_count_harvest_recursive.py
    ├── ex7/
    │   └── ft_seed_inventory.py
    └── main.py
"""
import importlib.util
import sys
from pathlib import Path

# Where to look for each exercise (relative to the folder containing main.py)
EXERCISE_DIRS = {
    "ft_hello_garden": "ex0",
    "ft_garden_name": "ex1",
    "ft_plot_area": "ex2",
    "ft_harvest_total": "ex3",
    "ft_plant_age": "ex4",
    "ft_water_reminder": "ex5",
    "ft_count_harvest_iterative": "ex6",
    "ft_count_harvest_recursive": "ex6",
    "ft_seed_inventory": "ex7",
}

BASE_DIR = Path(__file__).resolve().parent


def find_exercise_file(name):
    """
    Return the Path to <name>.py or None if it cannot be found.

    Search order:
      1. the ex* folder mapped in EXERCISE_DIRS
      2. the root folder (backward compatible)
      3. any ex* folder
    """
    candidates = []

    ex_dir = EXERCISE_DIRS.get(name)
    if ex_dir:
        candidates.append(BASE_DIR / ex_dir / f"{name}.py")

    # Fallback: file directly next to main.py
    candidates.append(BASE_DIR / f"{name}.py")

    # Fallback: any ex* folder
    if BASE_DIR.is_dir():
        for folder in sorted(BASE_DIR.iterdir()):
            if folder.is_dir() and folder.name.startswith("ex"):
                candidates.append(folder / f"{name}.py")

    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def load_exercise(name):
    """
    Load the exercise module from its path and return (module, path).
    Forces a fresh import so edits are picked up.
    """
    path = find_exercise_file(name)
    if path is None:
        raise FileNotFoundError(name)

    # Remove any previously cached version so we re-import
    sys.modules.pop(name, None)

    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create import spec for {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module, path


def test_ft_exercise(exercise_file_name):
    """
    This function tries to run one of your exercises.

    Looks for <exercise_file_name>.py inside the corresponding ex* folder,
    imports it, then calls <exercise_file_name>().

    For example: test_ft_exercise("ft_plot_area") will:
    - Look for a file called ft_plot_area.py
    - Import it
    - Call the function ft_plot_area() inside it
    """
    print(f"\n=== Testing {exercise_file_name} ===")

    try:
        ft_module, path = load_exercise(exercise_file_name)
        print(f"   Loaded from: {path}")
        ft_function = getattr(ft_module, exercise_file_name)

        # Special handling for ft_seed_inventory (Exercise 7)
        # This function takes parameters, unlike the others
        if exercise_file_name == "ft_seed_inventory":
            print("Testing with different seed types and units:\n")
            # Test with packets
            ft_function("tomato", 15, "packets")
            # Test with grams
            ft_function("carrot", 8, "grams")
            # Test with area
            ft_function("lettuce", 12, "area")
            # Test with unknown unit
            print("\nTesting with unknown unit:")
            ft_function("basil", 5, "unknown")
        else:
            # Run your function normally (no parameters)
            ft_function()

    except ImportError:
        expected_dir = EXERCISE_DIRS.get(exercise_file_name, "ex*")
        print(f"❌ Could not find {exercise_file_name}.py")
        print(f"   Expected around: {BASE_DIR / expected_dir}/")

    except AttributeError:
        print(f"❌ Could not find function {exercise_file_name}() in your file")
        print(f"   Make sure you have: def {exercise_file_name}():")

    except TypeError as error:
        msg = str(error)
        print(f"❌ Type error: {error}")
        if exercise_file_name == "ft_seed_inventory":
            if "missing" in msg and "required positional argument" in msg:
                print(
                    "   For exercise 7, make sure your function \
                    takes parameters:"
                )
                print(
                    f"   def {exercise_file_name}"
                    "(seed_type: str, quantity: int, unit: str) -> None:"
                )
        else:
            print("   Your function should not take any parameters")

    except Exception as error:
        print(f"❌ Error running your function: {error}")
        print("   Check your code for syntax errors")


def main():
    """Run main function - this runs when you execute: python3 main.py ."""
    print("🌱 Welcome to Growing Code! 🌱")
    print("This helper will test your exercises for you.")
    print("\nWhich exercise would you like to test?")
    print()
    print("0 - ft_hello_garden     (Say hello to the garden community)")
    print("1 - ft_garden_name      (Display garden name)")
    print("2 - ft_plot_area        (Calculate garden plot area)")
    print("3 - ft_harvest_total    (Add up harvest weights)")
    print("4 - ft_plant_age        (Check if plant is ready)")
    print("5 - ft_water_reminder   (Check if plants need water)")
    print("6 - ft_count_harvest    (Count days to harvest)")
    print("7 - ft_seed_inventory   (Seed inventory with type hints)")
    print("a - test all exercises")
    print()

    choice = input("Enter your choice: ")

    # Test the exercise based on user choice
    if choice == "0":
        test_ft_exercise("ft_hello_garden")
    elif choice == "1":
        test_ft_exercise("ft_garden_name")
    elif choice == "2":
        test_ft_exercise("ft_plot_area")
    elif choice == "3":
        test_ft_exercise("ft_harvest_total")
    elif choice == "4":
        test_ft_exercise("ft_plant_age")
    elif choice == "5":
        test_ft_exercise("ft_water_reminder")
    elif choice == "6":
        test_ft_exercise("ft_count_harvest_iterative")
        test_ft_exercise("ft_count_harvest_recursive")
    elif choice == "7":
        test_ft_exercise("ft_seed_inventory")
    elif choice == "a":
        # Test all exercises one by one
        test_ft_exercise("ft_hello_garden")
        test_ft_exercise("ft_garden_name")
        test_ft_exercise("ft_plot_area")
        test_ft_exercise("ft_harvest_total")
        test_ft_exercise("ft_plant_age")
        test_ft_exercise("ft_water_reminder")
        test_ft_exercise("ft_count_harvest_iterative")
        test_ft_exercise("ft_count_harvest_recursive")
        test_ft_exercise("ft_seed_inventory")
    else:
        print("❌ Invalid choice! Please enter 0, 1, 2, 3, 4, 5, 6, 7, or a")


# This line means: "If someone runs this file directly, call main()"
# You don't need to understand this yet, just know it makes the program start
if __name__ == "__main__":
    main()
