# Customer Document - Part B

This is the optimized one-week collection plan (Solution 2) for the Oklahoma Mothers' Milk Bank. All 36 depots receive a truck pickup over four days, Monday through Thursday, with Friday left free and no direct shipments. The plan costs \$655.31 per week: \$191.06 (22.6%) less than the Solution 1 plan. It is the lowest-cost plan possible under the operating rules and cost inputs for this case study.

## Schedule

There are four routes, Monday through Thursday. Each starts and ends at the Oklahoma Mothers' Milk Bank. Friday has no route. However, each day is interchangeable and the solution would still be optimal. This is just sorted by longest route first.

**Direct shipments:** None. Every depot is picked up by the truck.

**Monday route** (704.63 min, 799.87 mi)

1. Shawnee Mission MC
2. KUMC - University of Kansas Health System
3. Andrew County
4. KUMC - Kansas Health Systems – St. Francis Campus
5. Edmond Hope Center

**Tuesday route** (699.68 min, 742.25 mi)

1. Tulsa Hillcrest Hospital
2. YWCA South
3. YWCA East
4. St. John Owasso
5. Jane Phillips Medical Center
6. Woven Leaf
7. Southeast KS Health Department
8. Flint Hills - Riley County Health Department
9. Salina Regional
10. Kansas Birth Justice Society

**Wednesday route** (641.88 min, 653.46 mi)

1. St. Anthony Shawnee Hospital
2. OBI
3. Washington Regional Medical Center
4. McIntosh County
5. McAlester Regional Health
6. Pontotoc County
7. Carter County Health Department
8. South Central Medical Center
9. Cleveland County Moore
10. OU Children’s Hospital

**Thursday route** (510.30 min, 498.67 mi)

1. Integris Southwest
2. Variety Care - Lafayette
3. Grady County
4. Comanche County Memorial Hospital
5. Jackson County Altus
6. Beckham County
7. Custer County
8. Alliance Health Woodward
9. Garfield County Health Department
10. Canadian Valley
11. Integris Baptist


## Cost Breakdown

The expected weekly cost is \$655.31: \$308.91 in driver labor, \$346.40 in truck fuel, and \$0.00 in direct shipping. The truck drives 2,556.50 minutes (42.61 hours) and 2,694.26 miles over the week.

| Day | Stops | Driving time | Driving miles | Labor cost | Fuel cost | Route cost |
| --- | --- | --- | --- | --- | --- | --- |
| Monday | 5 | 704.63 min (11.74 hr) | 799.87 | \$85.14 | \$102.84 | \$187.98 |
| Tuesday | 10 | 699.68 min (11.66 hr) | 742.25 | \$84.55 | \$95.43 | \$179.98 |
| Wednesday | 10 | 641.88 min (10.70 hr) | 653.46 | \$77.56 | \$84.02 | \$161.58 |
| Thursday | 11 | 510.30 min (8.51 hr) | 498.67 | \$61.66 | \$64.11 | \$125.78 |
| **Week** | **36** | **2,556.50 min (42.61 hr)** | **2,694.26** | **\$308.91** | **\$346.40** | **\$655.31** |

Every route stays within the 12-hour (720-minute) driving limit. Monday and Tuesday are the tightest, with about 15 and 20 minutes to spare, so a delay on those days could push the driver past the limit. Daily figures are rounded to the cent, so they may differ from the weekly totals by \$0.01.

## Compared with the Solution 1 Plan

Solution 2 saves \$191.06 a week and frees a full driving day compared with the Solution 1 (basic algorithm) plan.

|  | Solution 1 | Solution 2 | Difference |
| --- | --- | --- | --- |
| Route days | 5 | 4 | 1 fewer |
| Direct shipments | 1 | 0 | 1 fewer |
| Driving time | 3,242.70 min (54.04 hr) | 2,556.50 min (42.61 hr) | 686.20 min less |
| Truck miles | 3,533.26 | 2,694.26 | 839.00 fewer |
| Driver labor | \$391.83 | \$308.91 | \$82.92 less |
| Truck fuel | \$454.28 | \$346.40 | \$107.88 less |
| Direct shipping | \$0.27 | \$0.00 | \$0.27 less |
| **Total weekly cost** | **\$846.37** | **\$655.31** | **\$191.06 less (22.6%)** |

The savings come from grouping depots that lie in the same direction. Solution 1 drove to Andrew County alone on Friday, a 648-minute round trip; Solution 2 adds it to the Kansas City trip on Monday. Solution 2 also picks up the 14 depots the depot list marks for shipping: a truck already passing nearby collects them for less than the \$1.00-per-mile shipping rate.

## Assumptions and Context

The plan uses the same assumptions as the Solution 1 plan, so the two can be compared directly.

- Every depot has milk ready at the start of the week, and one pickup or one shipment clears it. New donations during the week are not included.
- One driver and one truck make at most one route per weekday. Each route starts and ends at the milk bank.
- The 720-minute limit counts driving time only, including the drive back to the bank. Loading and stop time are not included, so the driver's actual workday will be longer than the driving times shown. This matters most on Monday and Tuesday.
- Driving times and distances come directly from the supplied workbook, by direction of travel. Traffic and weather are not modeled.
- Costs use the case's classroom estimates: \$7.25 per driving hour for labor, \$2.70 per gallon of fuel at 21 miles per gallon, and \$1.00 per mile for direct shipping. These are not current market rates.
- Truck capacity, depot opening hours and shipping transit time are not considered.
- "Lowest-cost plan possible" means that, under these rules and costs, the optimization solver proved no other plan costs less. Other plans with the same cost could exist.

This one-week plan does not show that depot freezers stay under their capacity of about 1,000 oz, or that milk stays within its six-month shelf life. Showing that would require each depot's current freezer level, a forecast of weekly donations (for example, from the 2023–2024 deposit records), and a multi-week plan that decides how often each depot is visited.
