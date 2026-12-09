# Robot ROI Calculator for Embodied AI

## An EAI-SI is worth its fee only if it cuts the cost per completed task

That is the test this repo applies. A second test follows from it: a Singapore team is viable only if robot sales cover its cost. Use the calculator in the browser (`index.html`, no install) or in Python (`robot_roi.py`). Both use the same formulas. The numbers below are the worked example from the source slides, not a forecast.

It answers two questions, in order:

1. **Does the system integrator pay?** Compare cost per completed task with and without the EAI-SI.
2. **Can sales carry the team?** Compare yearly team cost with profit per robot sold. Pooling demand is the answer to this question, not a third one.

## Use the calculator at the proof-of-value stage, not before

A robot passes through six stages. The calculator belongs at stage 4. Do not use it to skip the earlier ones.

| Stage | Question | What proves it |
| --- | --- | --- |
| 1. Demand qualification | Is there a credible requirement? | Task spec, budget, decision owner, customer engineering capability |
| 2. Proof of technology (POT) | Does the underlying tech work? | Hardware and model capability |
| 3. Proof of concept (POC) | Can it do the customer's task? | Adapted tech on the customer's application |
| 4. Proof of value (POV) | Does it make business sense? | Reliability, throughput, unit economics. This is where this calculator sits |
| 5. Commercial deployment | Will the customer adopt it? | Procurement, acceptance criteria, service obligations |
| 6. Commercial scale | Will the customer scale it? | Repeat customers, reusable engineering, sustainable margins |

Record how the robot performs without an SI before the first SI-led trial. Without that baseline, the uplift cannot be measured. No 2026 project had measured it yet when the source slides were written.

To use it, open `index.html` or run `python3 robot_roi.py`, then replace the defaults with your own measured inputs. Run the checks with `python3 -c "import test_robot_roi as t; [getattr(t, n)() for n in dir(t) if n.startswith('test_')]"`. All four tests must pass. They reproduce the slide numbers exactly.

## An SI pays only if completed tasks rise by at least 28.6 percent

Not every firm that installs robots is an EAI-SI. The test applies to the first three types below, and most strongly to the second, which works across robot brands.

| Type of firm | Example | Adapts the robot? | Answers for results? |
| --- | --- | --- | --- |
| EAI company with forward-deployed engineers | AI² Robotics | Yes, its own robots | Possibly |
| Independent EAI-SI, across robot brands | General Robotics, MindOn, Mistral, Flexion, Certis, Field AI, ST Engineering | Yes, advanced | If the contract says so |
| Reseller with baseline fine-tuning, no model development | Weston (Unitree, Stellaris/UBTech) | Yes, basic | Not known |
| Reseller, not an EAI-SI | Maju Robotics | Yes, basic set-up only | No |

A customer can buy in three ways: from the robot maker; from the maker and hire an EAI-SI; or pay an EAI-SI a monthly or per-task fee to supply and run the robot (robot-as-a-service). Under the third way, the fee covers the robot, installation and running costs, so do not count them twice.

Tasks completed a year:

`Q = R x H x D x U x A x S`

R is tasks per hour, H is scheduled hours per day, D is operating days, U is the share of scheduled time actually working, A is the share of time running without faults, and S is the share of tasks done right first time.

Cost per completed task:

`C_task = (C_robot + C_integration + C_operations + C_financing + C_risk) / Q`

Put supervision, recovery and rework in the cost. Do not also deduct the same downtime through U or A.

Worked example, one robot, 30 tasks an hour, 16 hours a day, 300 days a year:

|  | Robot maker only | With EAI-SI |
| --- | --- | --- |
| Yearly cost | S$210,000 | S$270,000 |
| Share of shift working | 70% | 80% |
| Share of time running without faults | 85% | 93% |
| Share of tasks done right first time | 80% | 93% |
| Tasks completed a year | 68,544 | 99,636 |
| Cost per completed task | S$3.06 | S$2.71 |

Break-even is 88,128 tasks, a 28.6 percent uplift. The slide table rounds this to 29 percent, and the slide chart reads about 30 percent. The example assumes a 45.4 percent uplift, so it clears the bar. The SI fee is S$60,000 a year, so the question is always whether the extra completed tasks are worth at least that much.

## A 10-person team needs 105 to 358 robot sales a year, so two or three pilot buyers cannot carry it

Robots needed a year:

`Robots needed = team cost / profit per robot`

Team cost is headcount times total business expenditure (TBE) per head. TBE covers all Singapore business spending: staff, premises, materials and other operating costs, divided by headcount.

| Cost level | TBE per head | 10-person team | Robots, gross margin | Robots, net margin |
| --- | --- | --- | --- | --- |
| Field AI | ~S$190k | S$1.90m | 105 | 180 |
| Dexmate | ~S$202k | S$2.02m | 112 | 192 |
| Sharpa | ~S$378k | S$3.78m | 208 | 358 |

Gross margin is the go/no-go test: does each sale leave enough to pay for a team at all? Net margin is the long-term test: can the team be carried after the company's other costs, year after year? Halve the team cost, then round up, for a 5-person team: 53 gross and 90 net robots at Field AI level.

The price and margins come from one public case, Unitree in 2025. Humanoid revenue was RMB 867.83m over more than 5,500 units, so the price is at most RMB 157,787, about S$30,169. Gross margin was 60.27 percent (S$18,183 per robot) and net margin about 35 percent (S$10,559 per robot). Because the unit count is a lower bound, the price is an upper bound, and the robots-needed figures are minimums. Other ventures publish little on margins.

Two or three pilot buyers fall far short of 105 to 358 robots. One large buyer testing many startups leaves each venture with too little work for a local team. Three ways to combine buyers were proposed, and each has a catch:

| Way to combine buyers | What it needs | Main risk |
| --- | --- | --- |
| 1. Develop together | Buyers agree one spec and share engineering | Competing buyers may not share specifications or data |
| 2. Buy together | Firm volume commitments across buyers | Public buyers must buy through open tender and cannot pre-commit to one vendor |
| 3. Shared fleet, SI-held | An SI or fleet owner holds robots and rents them out | Unused robots and resale risk sit with the fleet owner or government |

On current tech readiness, combining buyers will at best support initial pilots and limited scale deployment. The larger route is a group AI and robotics centre of excellence in Singapore: it sets one task spec, tests once, and rolls robots out across the group's regional sites.

| Group sites | Robots per site | Robots | Clears |
| --- | --- | --- | --- |
| 30 | 4 | 120 | Go/no-go (105+) |
| 60 | 3 | 180 | Long-term at lowest cost level (180) |
| 90 | 4 | 360 | Long-term at all cost levels (358+) |

A one-off rollout carries a team for one year. Sustaining it needs rollouts across several groups, new sites each year, or service revenue. Candidate groups already in the slides are Dairy Farm (DC picking), RWS (Agibot procurement), CDL/M Hotels and Frasers (hospitality), CapitaLand (property and FM), and PaxOcean (shipyard). The policy fit is NAIS 2.0 Industry Action 1: anchor new AI centres of excellence, and encourage producers and users to conduct value-creation activities here. Two risks to test before counting on this: business units may hold their own budgets, and robots pay back mainly where labour costs are high, so rollouts in lower-wage markets may not.

## What this calculator does not prove

- It does not prove a robot works or that an SI adds value. That is the POT, POC and measured POV stages, and the uplift data did not exist in 2026.
- It does not prove a team is viable on one deal. Gross margin covers the team only if the sales volume repeats each year.
- It does not transfer Unitree margins to other robot makers. Treat them as the only public benchmark, not as a typical case.

## The figures come from the EDB slides and one public prospectus

The source is the EDB slide set supplied with this repo: Part 2 conversion insights, the Unitree case study, Part 3 recommendations, the annex with both formulas and the worked arithmetic, and the six-stage gate. Unitree figures are from its STAR Market prospectus via the slides. TBE per head is reported EDB GV company data.
