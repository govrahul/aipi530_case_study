"""
Part A (Solution 1): Basic Heuristic One-Week Milk Collection Plan
Oklahoma Mothers' Milk Bank (OMMB) Case Study

Algorithm summary:
- Starts at the milk bank each weekday (up to 5 routes, Monday-Friday).
- Sorts unvisited depots by driving time from the current stop and picks the
  closest candidate whose addition plus return to the bank stays <= 720 minutes.
- Compares direct shipping cost ($1.00 * d_{v,B}) against the incremental truck
  cost of inserting depot v. If shipping is cheaper, assigns v to direct shipping,
  removes it from unvisited, and checks the next-closest candidate from the
  current stop. Otherwise, adds v to the route and moves to v.
- Ends a day's route by returning to the bank once no additional depot fits
  within 720 minutes. Any depots still unvisited after 5 days are assigned to
  direct shipping so every non-bank depot is served once.
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd


# ---------------------------------------------------------------------------
# 1. Configuration & Case Constants
# ---------------------------------------------------------------------------
DEPOT_FILE = Path("Data/Depot Information-1.xlsx")
DIST_FILE = Path("Data/Driving Distance and Time-1.xlsx")

DEPOT_SHEET = "Depots"
DIST_SHEET = "Sheet1"

BANK_NAME = "Oklahoma Mothers’ Milk Bank"
MAX_DAILY_MINUTES = 720.0
MAX_WEEKLY_ROUTES = 5
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Unrounded cost coefficients from case inputs
LABOR_RATE_PER_MIN = 7.25 / 60.0
FUEL_RATE_PER_MILE = 2.70 / 21.0
SHIP_RATE_PER_MILE = 1.00


# ---------------------------------------------------------------------------
# 2. Data Loading
# ---------------------------------------------------------------------------
def load_inputs(
    depot_path: Path = DEPOT_FILE, dist_path: Path = DIST_FILE
) -> tuple[list[str], dict[tuple[str, str], float], dict[tuple[str, str], float]]:
    depots_xls = pd.ExcelFile(depot_path)
    dist_xls = pd.ExcelFile(dist_path)

    if DEPOT_SHEET not in depots_xls.sheet_names:
        raise ValueError(f"Sheet '{DEPOT_SHEET}' not found in {depot_path}")
    if DIST_SHEET not in dist_xls.sheet_names:
        raise ValueError(f"Sheet '{DIST_SHEET}' not found in {dist_path}")

    depots_df = pd.read_excel(depots_xls, sheet_name=DEPOT_SHEET)
    dist_df = pd.read_excel(dist_xls, sheet_name=DIST_SHEET)

    all_depots = depots_df["Depot Designation"].dropna().tolist()
    if BANK_NAME not in all_depots:
        raise ValueError(f"Home bank '{BANK_NAME}' not found in {DEPOT_SHEET}")

    non_bank_depots = [d for d in all_depots if d != BANK_NAME]

    time_map: dict[tuple[str, str], float] = {}
    dist_map: dict[tuple[str, str], float] = {}

    for _, row in dist_df.iterrows():
        origin = str(row["Depot 1 Designation"])
        dest = str(row["Depot 2 Designation"])
        time_map[(origin, dest)] = float(row["Driving Time (minutes)"])
        dist_map[(origin, dest)] = float(row["Driving Distance (miles)"])

    return non_bank_depots, time_map, dist_map


# ---------------------------------------------------------------------------
# 3. Heuristic Collection Algorithm
# ---------------------------------------------------------------------------
def run_basic_collection_algorithm(
    non_bank_depots: list[str],
    time_map: dict[tuple[str, str], float],
    dist_map: dict[tuple[str, str], float],
) -> tuple[list[dict], list[str]]:
    def leg_cost(u: str, v: str) -> float:
        return LABOR_RATE_PER_MIN * time_map[(u, v)] + FUEL_RATE_PER_MILE * dist_map[(u, v)]

    def direct_ship_cost(depot: str) -> float:
        return SHIP_RATE_PER_MILE * dist_map[(depot, BANK_NAME)]

    def incremental_route_cost(curr: str, nxt: str) -> float:
        prior_return_leg = 0.0 if curr == BANK_NAME else leg_cost(curr, BANK_NAME)
        return leg_cost(curr, nxt) + leg_cost(nxt, BANK_NAME) - prior_return_leg

    unvisited: set[str] = set(non_bank_depots)
    direct_ship_depots: list[str] = []
    routes: list[dict] = []

    while unvisited and len(routes) < MAX_WEEKLY_ROUTES:
        curr = BANK_NAME
        curr_time = 0.0
        curr_dist = 0.0
        stops: list[str] = []

        while unvisited:
            # Nearest unvisited depots first by driving time from current location
            candidates = sorted(list(unvisited), key=lambda d: time_map[(curr, d)])
            step_taken = False

            for nxt in candidates:
                total_with_return = curr_time + time_map[(curr, nxt)] + time_map[(nxt, BANK_NAME)]
                if total_with_return <= MAX_DAILY_MINUTES:
                    if direct_ship_cost(nxt) < incremental_route_cost(curr, nxt):
                        # Direct shipping is cheaper than adding nxt to this route
                        direct_ship_depots.append(nxt)
                        unvisited.remove(nxt)
                        step_taken = True
                        break
                    else:
                        # Add nxt as the next stop on the current route
                        curr_time += time_map[(curr, nxt)]
                        curr_dist += dist_map[(curr, nxt)]
                        stops.append(nxt)
                        unvisited.remove(nxt)
                        curr = nxt
                        step_taken = True
                        break

            if not step_taken:
                break

        if stops:
            # Close out the route by returning to the bank
            curr_time += time_map[(curr, BANK_NAME)]
            curr_dist += dist_map[(curr, BANK_NAME)]
            routes.append(
                {
                    "day": WEEKDAYS[len(routes)],
                    "stops": stops,
                    "minutes": curr_time,
                    "miles": curr_dist,
                    "labor_cost": LABOR_RATE_PER_MIN * curr_time,
                    "fuel_cost": FUEL_RATE_PER_MILE * curr_dist,
                }
            )
        else:
            break

    # Any depots remaining unvisited after 5 routes ship directly
    for rem in sorted(list(unvisited)):
        direct_ship_depots.append(rem)
        unvisited.remove(rem)

    return routes, direct_ship_depots


# ---------------------------------------------------------------------------
# 4. Feasibility Checks & Reporting
# ---------------------------------------------------------------------------
def validate_and_summarize(
    non_bank_depots: list[str],
    dist_map: dict[tuple[str, str], float],
    routes: list[dict],
    direct_ship_depots: list[str],
) -> None:
    routed_depots = [stop for rt in routes for stop in rt["stops"]]

    # Rule checks
    assert len(routed_depots) + len(direct_ship_depots) == len(non_bank_depots), (
        "Total served depots must equal 36."
    )
    assert len(set(routed_depots).intersection(set(direct_ship_depots))) == 0, (
        "A depot cannot be both picked up and shipped directly."
    )
    assert set(routed_depots).union(set(direct_ship_depots)) == set(non_bank_depots), (
        "Every non-bank depot must be served."
    )
    assert len(routes) <= MAX_WEEKLY_ROUTES, "Cannot exceed 5 weekday routes."
    for rt in routes:
        assert rt["minutes"] <= MAX_DAILY_MINUTES + 1e-9, (
            f"{rt['day']} route exceeds 720 minutes ({rt['minutes']:.2f})."
        )

    total_minutes = sum(rt["minutes"] for rt in routes)
    total_miles = sum(rt["miles"] for rt in routes)
    total_labor = sum(rt["labor_cost"] for rt in routes)
    total_fuel = sum(rt["fuel_cost"] for rt in routes)
    total_shipping = sum(SHIP_RATE_PER_MILE * dist_map[(d, BANK_NAME)] for d in direct_ship_depots)
    total_cost = total_labor + total_fuel + total_shipping

    print("=" * 72)
    print("SOLUTION 1: BASIC HEURISTIC ONE-WEEK COLLECTION PLAN")
    print("=" * 72)
    print(f"Direct Shipping Depots ({len(direct_ship_depots)}):")
    if direct_ship_depots:
        for d in direct_ship_depots:
            d_cost = SHIP_RATE_PER_MILE * dist_map[(d, BANK_NAME)]
            print(f"  - {d} ({dist_map[(d, BANK_NAME)]:.2f} mi to bank -> ${d_cost:.2f})")
    else:
        print("  - None")

    print(f"\nTruck Pickup Routes Used: {len(routes)} of {MAX_WEEKLY_ROUTES}")
    for rt in routes:
        print(
            f"\n  {rt['day']}: {len(rt['stops'])} stops | "
            f"{rt['minutes']:.2f} min ({rt['minutes']/60:.2f} hrs) | "
            f"{rt['miles']:.2f} mi | "
            f"Labor: ${rt['labor_cost']:.2f} | Fuel: ${rt['fuel_cost']:.2f}"
        )
        for idx, stop in enumerate(rt["stops"], start=1):
            print(f"    {idx}. {stop}")

    print("\n" + "-" * 72)
    print("WEEKLY OPERATIONAL & COST SUMMARY")
    print("-" * 72)
    print(f"Total Pickup Stops Served: {len(routed_depots)}")
    print(f"Total Direct Shipments:    {len(direct_ship_depots)}")
    print(f"Total Driving Time:        {total_minutes:.2f} min ({total_minutes/60:.2f} hrs)")
    print(f"Total Truck Miles:         {total_miles:.2f} mi")
    print(f"Driver Labor Cost:         ${total_labor:.2f}")
    print(f"Truck Fuel Cost:           ${total_fuel:.2f}")
    print(f"Direct Shipping Cost:      ${total_shipping:.2f}")
    print(f"Total Weekly Cost:         ${total_cost:.2f}")
    print("=" * 72)


def main() -> None:
    non_bank_depots, time_map, dist_map = load_inputs()
    routes, direct_ship_depots = run_basic_collection_algorithm(
        non_bank_depots, time_map, dist_map
    )
    validate_and_summarize(non_bank_depots, dist_map, routes, direct_ship_depots)


if __name__ == "__main__":
    main()