# Mathematical Formulation Document - Part B

## Overview

The Part B model is a mixed-integer linear program that picks the lowest-cost one-week collection plan for the 36 OMMB depots. For every depot it decides whether to ship directly or wait for a pickup, and it chooses the ordered stops on up to five daily truck routes. It minimizes driver labor plus fuel for every truck leg, plus direct shipping costs.

The formulation extends the capacitated vehicle routing model from class. It keeps the same arc variables and the same idea of a running label that grows along a route. Here the label is elapsed driving time instead of truck load, which enforces the 12-hour limit and rules out loops that skip the bank. A ship-or-pickup variable is added for each depot. The model was implemented in Python with Pyomo and solved twice: with GLPK, the solver used in class, and with HiGHS, which proved its plan optimal.

## Sets and Indices

| Symbol | Definition |
| --- | --- |
| $V$ | All locations: the Oklahoma Mothers' Milk Bank $B$ plus the 36 depots (37 locations); indexed by $i$, $j$, $k$ |
| $C = V \setminus \{B\}$ | The 36 depots that must be served |
| $A = \{(i,j) \in V \times V : i \ne j\}$ | Directed arcs (1,332). Arc $(i,j)$ is a drive from $i$ to $j$; $(j,i)$ is a separate arc because times and distances differ by direction |

## Parameters

All values come from the case or the supplied data files. The cost coefficients are used unrounded.

| Symbol | Meaning | Value / source | Unit |
| --- | --- | --- | --- |
| $t_{ij}$ | Driving time from $i$ to $j$ | Driving Distance and Time-1.xlsx | minutes |
| $d_{ij}$ | Driving distance from $i$ to $j$ | Driving Distance and Time-1.xlsx | miles |
| $c^{\text{labor}}$ | Driver labor cost per driving minute | 7.25 / 60 = 0.120833 | \$ per minute |
| $c^{\text{fuel}}$ | Fuel cost per mile | 2.70 / 21 = 0.128571 | \$ per mile |
| $c^{\text{ship}}$ | Direct shipping rate, depot to bank | 1.00 | \$ per mile |
| $c_{ij}$ | Cost of driving arc $(i,j)$: $c^{\text{labor}} t_{ij} + c^{\text{fuel}} d_{ij}$ | derived | \$ |
| $K$ | Maximum routes in the week (one per weekday) | 5 | routes |
| $T$ | Maximum driving time per route, including the return | 720 | minutes |
| $e_i$ | Fastest possible drive from the bank to depot $i$ | shortest path over $t$ | minutes |
| $h_i$ | Fastest possible drive from depot $i$ back to the bank ($h_B = 0$) | shortest path over $t$ | minutes |

The fastest-drive times $e_i$ and $h_i$ are computed from the supplied times with a shortest-path calculation (Floyd–Warshall). For this data, the direct leg to or from the bank is always the fastest, so $e_i = t_{Bi}$ and $h_i = t_{iB}$.

## Decision Variables

| Variable | Domain | Meaning |
| --- | --- | --- |
| $x_{ij}$ | $\{0, 1\}$ for every $(i,j) \in A$ | 1 if the truck drives directly from $i$ to $j$ |
| $s_i$ | $\{0, 1\}$ for every $i \in C$ | 1 if depot $i$ ships its milk directly to the bank |
| $f_{ij}$ | continuous, $0 \le f_{ij} \le T$ for every $(i,j) \in A$ | Elapsed driving minutes when the truck reaches $j$ along arc $(i,j)$; 0 if the arc is not used |

There is no route or day index. As in the class VRP with identical trucks, each selected departure from the bank starts one route. The five weekdays are interchangeable under the operating rules, so the routes are assigned to Monday through Friday after solving, longest route first. A depot receives a pickup exactly when $s_i = 0$.

The model has 1,368 binary variables (1,332 arcs and 36 shipping decisions) and 1,332 continuous time-flow variables.

## Objective Function

Minimize total weekly cost: driver labor and fuel for every truck leg, including departures from and returns to the bank, plus direct shipping.

$$
\min \; \sum_{(i,j) \in A} \left( c^{\text{labor}}\, t_{ij} + c^{\text{fuel}}\, d_{ij} \right) x_{ij} \;+\; \sum_{i \in C} c^{\text{ship}}\, d_{iB}\, s_i
$$

The first sum is labor plus fuel. For a route with $T$ minutes and $D$ miles it equals $7.25 \times T/60 + (2.70/21) \times D$, the route-cost formula in the case. The second sum charges \$1.00 per mile of the one-way depot-to-bank distance, once per shipping depot, regardless of volume. The three components (labor, fuel, shipping) are reported separately.

## Constraints

**(1) Enter each depot exactly once, or ship it.** Every depot is either reached by exactly one truck leg or shipped, never both.

$$
\sum_{i \in V,\, i \ne j} x_{ij} + s_j = 1 \qquad \forall\, j \in C
$$

**(2) Leave each depot exactly once, or ship it.** A depot the truck enters, it also leaves, so a route cannot end at a depot. A shipped depot has no truck legs at all.

$$
\sum_{j \in V,\, j \ne i} x_{ij} + s_i = 1 \qquad \forall\, i \in C
$$

**(3) Departures from the bank.** Each departure starts one route, and there is at most one route per weekday. Unused weekdays are allowed.

$$
\sum_{j \in C} x_{Bj} \le K
$$

**(4) Returns to the bank.** Every route that leaves the bank returns to it.

$$
\sum_{i \in C} x_{iB} = \sum_{j \in C} x_{Bj}
$$

**(5) Time on the first leg.** A route's clock starts at 0 at the bank, so the truck reaches its first stop $j$ after $t_{Bj}$ minutes.

$$
f_{Bj} = t_{Bj}\, x_{Bj} \qquad \forall\, j \in C
$$

**(6) Time flow.** The elapsed time on the leg leaving depot $i$ equals the elapsed time on arrival plus that leg's driving time. This is the class load-propagation constraint with minutes in place of load. It also eliminates subtours: summed around a loop of depots that skips the bank, the flow terms cancel, leaving 0 = total loop time > 0, which is impossible.

$$
\sum_{j \in V,\, j \ne i} f_{ij} \;-\; \sum_{k \in V,\, k \ne i} f_{ki} \;=\; \sum_{j \in V,\, j \ne i} t_{ij}\, x_{ij} \qquad \forall\, i \in C
$$

**(7) Earliest arrival.** If the truck drives from depot $i$ to $j$, it cannot reach $j$ sooner than the fastest drive to $i$ plus the leg $i \to j$. This bound is always valid and tightens the model.

$$
f_{ij} \ge (e_i + t_{ij})\, x_{ij} \qquad \forall\, (i,j) \in A,\; i \ne B
$$

**(8) Latest arrival and the 720-minute limit.** The truck must reach $j$ early enough to drive home within $T$ minutes. For a return leg ($j = B$, $h_B = 0$) this reads $f_{iB} \le T$, which is the 12-hour rule with the return included. If the arc is unused, the right side is 0, so the flow is forced to 0. This links $f$ to $x$.

$$
f_{ij} \le (T - h_j)\, x_{ij} \qquad \forall\, (i,j) \in A,\; i \ne B
$$

**(9) Domains.**

$$
x_{ij} \in \{0,1\} \;\; \forall (i,j) \in A, \qquad s_i \in \{0,1\} \;\; \forall i \in C, \qquad 0 \le f_{ij} \le T \;\; \forall (i,j) \in A
$$

**Why time flow on arcs instead of time labels on depots.** A version that copied the class approach more directly, with one time label per depot and the big-M constraint $u_j \ge u_i + t_{ij} - M(1 - x_{ij})$, was also tested. In a test with the HiGHS solver and a 10-minute limit, its best plan cost \$849.26, more than the Part A plan. The time-flow version with constraints (7) and (8) found much better plans, because its linear relaxation is far tighter: the lower bound at the start of the search was \$544.65 instead of \$393.38.

## How the Formulation Satisfies the Operating Rules

| Operating rule (case) | Where the model enforces it |
| --- | --- |
| 1. The bank is home base; every depot is served exactly once, by one pickup or one shipment | The bank is outside $C$, so it has no service constraint. (1) and (2) give each depot exactly one entering leg and one leaving leg, or $s_i = 1$ and none |
| 2. One driver, at most one route per weekday (at most 5) | (3) allows at most $K = 5$ departures; routes are then given distinct weekdays |
| 2. Each route starts and ends at the bank | (2), (4) and (6): legs leave every visited depot, every departure has a return, and loops that skip the bank are infeasible |
| 2. At most 720 driving minutes per route, including the return | (5) and (6) accumulate driving time along the route; (8) on the return leg caps it at $T = 720$ |
| 3. Pickup vs. shipping is decided for every depot; a shipping depot is excluded from routes | $s_i$ is a free decision for all 36 depots; $s_i = 1$ forces all of depot $i$'s legs to 0 through (1) and (2) |
| 4. Use the supplied times and distances, keeping direction | $t_{ij}$ and $d_{ij}$ are read pair by pair; arcs $(i,j)$ and $(j,i)$ are separate variables |
| 5. A visit or shipment removes all milk; truck volume, loading time, opening hours and transit time are ignored | No volume, load or service-time terms appear; shipping does not use driver time |
| Cost inputs | Objective uses $c^{\text{labor}} = 7.25/60$, $c^{\text{fuel}} = 2.70/21$ and $c^{\text{ship}} = 1.00$ unrounded, on every leg including departure and return |
| 6. Freezer capacity and expiration are outside the model | Not modeled (see Limitations) |

## Assumptions

These are the same assumptions used for the Part A plan, so the two solutions can be compared directly.

- Every depot has milk ready at the start of the week, and one visit or one shipment clears it.
- The five weekdays are interchangeable. No depot has a required day, so any route can run on any weekday. Routes are listed Monday through Friday from longest to shortest driving time.
- Labor is paid only for driving minutes. There is no loading, stop or overnight time, and no fixed cost for using a route.
- Driving times and distances come straight from the workbook, by direction. No travel-time variability is modeled.
- Shipping costs \$1.00 per mile of the supplied one-way depot-to-bank distance, once per shipping depot, and uses no driver time.
- There is no truck volume limit, and no limit on how many depots ship.
- The workbook's region and shipping labels describe current practice and are not imposed on the model.

## Implementation and Solver Status

The formulation is implemented in `optimized_collection.ipynb` as a Pyomo `AbstractModel`. Each constraint above is one Pyomo rule with a matching name (for example, constraint (6) is `Time_Flow_Rule`), and the data come from the given spreadsheets from class. The model has 2,700 variables and was solved twice on the same data. The first solve used GLPK (Pyomo solver `glpk`) with a 1,200-second time limit. The lower bound is read from GLPK's branch-and-bound log. The second solve used HiGHS (Pyomo solver `appsi_highs`) with the same time limit, on a separate copy of the model.

Solution 2 is the HiGHS plan, which HiGHS proved optimal at \$655.31. GLPK stopped at its time limit with a feasible plan \$32.73 more expensive.

| Result | GLPK | HiGHS (Solution 2) |
| --- | --- | --- |
| Termination condition | Time limit reached (1,200 s) | Optimal |
| Best plan found (objective) | \$688.04 | \$655.31 |
| Lower bound on the minimum cost | \$581.36 | \$655.31 |
| Optimality gap | 15.5% | 0% (within HiGHS's 0.01% tolerance) |
| Status | Feasible, not proven optimal | **Proven optimal** |
| Routes used | 4 of 5 | 4 of 5 (Monday–Thursday) |
| Depots shipped directly | 0 | 0 |
| Driver labor / fuel / shipping | \$321.13 / \$366.91 / \$0.00 | \$308.91 / \$346.40 / \$0.00 |
| Driving time | 2,657.62 min (44.29 h) | 2,556.50 min (42.61 h) |
| Truck miles | 2,853.73 | 2,694.26 |

A feasible solution satisfies every constraint. A proven optimal solution also comes with a lower bound equal to its cost, so no feasible plan can be cheaper. GLPK's plan is feasible, and its bound shows it is at most 15.5% above the minimum. HiGHS closed the gap, so its plan is the minimum-cost plan under the case's rules and cost inputs. Other plans with the same cost could exist, but none cost less. Both solvers worked on the identical formulation and data, so the difference comes from the solver alone.

Each plan was checked independently against the operating rules and the raw data. Each depot is served exactly once, at most five routes are used, and no route exceeds 720 minutes (the longest optimal route is 704.63 minutes). The recomputed cost equals the objective value.

Compared with the Part A plan (\$846.37), the optimal plan costs \$191.06 (22.6%) less. It needs 686.20 fewer driving minutes, 839.00 fewer truck miles, and one fewer route day. Most of the saving comes from grouping: Andrew County shares the Kansas City trip instead of taking a day of its own, and the Tulsa, Arkansas and southeast Kansas depots ride along with routes that already pass near them.

## Limitations

- **Proof depends on the solver.** Routing problems with a per-route time limit have weak linear relaxations. GLPK could not close its gap in 20 minutes, while HiGHS proved optimality within the same limit. With GLPK alone, the plan would be feasible but unproven.
- **The proof covers the model, not the real operation.** The plan is optimal only for the supplied times, distances and cost inputs. The GLPK result stopped on a time limit, so rerunning it on another computer could return a different plan. The HiGHS result is proven, so a rerun should return the same cost, though possibly a different plan with that cost.
- **One week only, with no freezer or expiration constraints.** The model assumes every depot is cleared once. It does not show that freezers stay under about 1,000 oz or that milk stays within its six-month shelf life. Supporting those claims would need each depot's current freezer level, a weekly donation forecast built from the 2023–2024 deposit history, and a multi-week model with inventory variables, a capacity limit per depot, and visit frequency as a decision.
- **Simplified costs and operations.** The model leaves out stop and loading time, depot opening hours, truck volume, overtime, vehicle wear, real carrier rates, and traffic variability. Any of these could change which depots should ship or how the routes are grouped.
