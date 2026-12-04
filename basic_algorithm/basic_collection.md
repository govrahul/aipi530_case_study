# Basic Milk Collection Heuristic

This document explains the basic collection algorithm in
`basic_algorithm/basic_collection.py`.

## Purpose

The algorithm creates a one-week milk collection plan for the Oklahoma
Mothers' Milk Bank. It decides whether each depot should be:

- visited by a truck route, or
- assigned to direct shipping.

The plan may use at most five routes, from Monday through Friday.

## Inputs

The program reads:

- `Data/Depot Information-1.xlsx`, sheet `Depots`
- `Data/Driving Distance and Time-1.xlsx`, sheet `Sheet1`

The depot list includes the milk bank and 36 other depots. The distance file
provides a driving time and distance for depot pairs.

## How the algorithm works

### 1. Start with an empty route

For each weekday, the truck starts at the milk bank and has 720 minutes
available for the complete route, including the return to the bank.

### 2. Find the next nearest depot

From the truck's current location, the algorithm lists all remaining depots
and sorts them by travel time. It examines candidates beginning with the
closest one.

For a candidate depot, the algorithm first checks whether the candidate can
be added and the truck can still return to the bank within 720 minutes.

### 3. Compare route pickup with direct shipping

If the candidate fits within the daily limit, the program compares two costs:

- **Direct shipping cost:** $1.00 per mile from the depot to the bank.
- **Incremental truck cost:** the added labor and fuel cost of visiting the
  depot at this point in the route.

Truck cost has these components:

- Labor: driving time in minutes multiplied by $7.25 / 60 per minute.
- Fuel: driving miles multiplied by $2.70 / 21 per mile.

If direct shipping is cheaper, the depot is assigned to direct shipping and
removed from the remaining depot list. The algorithm then resumes checking
remaining depots from the current location.

Otherwise, the depot is added to the day's route. The truck moves to that
depot, and the process repeats.

### 4. Finish the route

When no remaining depot can be added within the 720-minute limit, the truck
returns to the bank and the route is recorded for that weekday.

The algorithm then starts the next weekday if more depots remain. If all five
weekdays are used, any remaining depots are assigned to direct shipping.

## Assumptions

- Every non-bank depot must be served exactly once.
- Each depot is visited no more than once in this plan.
- There is no depot collection-volume or truck-cargo capacity constraint.
- A route has no fixed start cost or overnight cost.
- The 720-minute limit includes travel to every depot and the final return
  to the bank.
- Driving times and distances are taken directly from the provided workbook.
- Labor is charged for every minute driven; no non-driving time is included.
- The reported fuel cost uses the case coefficient of $2.70 per 21 miles.
- Direct shipping cost is $1.00 per mile from the depot to the bank.
- Depots with equal travel time are treated as ties. The implementation does
  not use a separate depot name rule to break those ties.
- The algorithm is a greedy heuristic, not a global optimization method. It
  chooses locally based on nearest depot and shipping-versus-route cost, so
  the result is not guaranteed to be the lowest-cost plan possible.
- If fewer than five routes are needed, unused weekdays are not reported.

## Result

The program produced 5 truck routes and 1 direct-shipment assignment.

| Day | Stops | Driving time | Driving miles | Labor cost | Fuel cost |
|---|---:|---:|---:|---:|---:|
| Monday | 17 | 700.02 min (11.67 hr) | 679.89 | $84.59 | $87.41 |
| Tuesday | 8 | 598.45 min (9.97 hr) | 606.49 | $72.31 | $77.98 |
| Wednesday | 6 | 694.25 min (11.57 hr) | 794.15 | $83.89 | $102.10 |
| Thursday | 3 | 601.95 min (10.03 hr) | 656.24 | $72.74 | $84.37 |
| Friday | 1 | 648.03 min (10.80 hr) | 796.49 | $78.30 | $102.41 |

### Monday route

1. Integris Southwest
2. Variety Care - Lafayette
3. Cleveland County Moore
4. Integris Baptist
5. Canadian Valley
6. Edmond Hope Center
7. St. Anthony Shawnee Hospital
8. Pontotoc County
9. McAlester Regional Health
10. McIntosh County
11. YWCA East
12. YWCA South
13. Tulsa Hillcrest Hospital
14. OBI
15. St. John Owasso
16. Jane Phillips Medical Center
17. Garfield County Health Department

### Tuesday route

1. Grady County
2. South Central Medical Center
3. Carter County Health Department
4. Comanche County Memorial Hospital
5. Jackson County Altus
6. Beckham County
7. Custer County
8. Alliance Health Woodward

### Wednesday route

1. Kansas Birth Justice Society
2. Salina Regional
3. Flint Hills - Riley County Health Department
4. KUMC - Kansas Health Systems - St. Francis Campus
5. Shawnee Mission MC
6. KUMC - University of Kansas Health System

### Thursday route

1. Washington Regional Medical Center
2. Woven Leaf
3. Southeast KS Health Department

### Friday route

1. Andrew County

### Direct shipment

- OU Children's Hospital: 0.27 miles to the bank; $0.27 shipping cost.

## Weekly totals

- Depots visited by truck: 35
- Depots shipped directly: 1
- Total driving time: 3,242.70 minutes (54.04 hours)
- Total truck miles: 3,533.26
- Driver labor cost: $391.83
- Truck fuel cost: $454.28
- Direct shipping cost: $0.27
- **Total weekly cost: $846.37**
