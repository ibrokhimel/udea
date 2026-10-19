# Python guide for Task 5: only what you've been taught

I checked your Python module (UDE4070CM) weeks 1–5. Build the CW1 program **only from these**, so it's clearly
your level and you can explain every line in the viva. (Wiki notes: `UDEA-Wiki/wiki/ude4070cm/`)

## What you've learned so far → where it fits in CW1
| Course topic (week) | Brief requirement it satisfies |
|---|---|
| input(), int()/float(), f-strings (W1) | "accept, process and output data" |
| Functions with parameters + return (W2) | clean structure, "match the algorithm" |
| if / elif / else, and/or (W2) | **selection**, decision criteria from your gap analysis |
| while / for loops, accumulator (W3) | **iteration** (e.g. several phones in a fleet, a menu that repeats) |
| Lists (W3–W5) | "suitable data structures" |
| Linear search (W4) | finding a phone/driver in the fleet list |
| Bubble / selection sort (W4–W5) | ranking phones by upgrade priority |
| try / except ValueError (appears in the W1–W2 notes; your lectures may not have covered it in depth yet, so ask me to explain it) | "**input validation and error handling**" |
| Tkinter (W1, W4 exercises 8–9) | optional GUI, only if you're comfortable |

The closest course exercises to copy the *style* of (not the content):
- **W4 Mini ATM / W2 Simple ATM**: menu loop + functions + validation
- **W4 Parcel tracking (linear search)**: delivery theme, almost your business!
- **W5 Delivery time organizer (selection sort)**: also delivery-themed

## Program idea options (pick one; you design and write it)
1. **Single-phone Upgrade Advisor:** input one phone's specs → compare with minimum courier requirements → output KEEP / UPGRADE + reasons.
2. **Fleet Upgrade Planner** (stronger): a list of the company's phones → check each → sort by priority → total upgrade cost.
3. Add-on for either: a **security check** (is the phone past support end? last patch date?).

Decide your **minimum requirements** from YOUR gap analysis (e.g. battery ≥ ?, security support = yes, IP rating?).
That link (gap analysis → requirements → flowchart → algorithm → code) is worth marks: section c) asks for it.

## Checklist the brief asks for
- [ ] Matches your algorithm step by step (same names, same order)
- [ ] Accepts input, processes it, shows meaningful output
- [ ] Validates input (ranges, empty values, wrong types) with clear messages
- [ ] try/except so it never crashes on bad input
- [ ] Uses sequence + selection + iteration
- [ ] "Secure and responsible data handling": e.g. don't store customer data, mask IDs, no passwords in code
- [ ] **Test table**: at least 5 tests: normal, boundary (e.g. exactly the minimum), invalid type, out of range, empty input
- [ ] Screenshots of each test running + key code excerpts in the report

## Test table template (put in report)
| # | Input | Expected | Actual | Pass? |
|---|---|---|---|---|
| 1 | normal value | | | |
| 2 | boundary value | | | |
| 3 | out of range | | | |
| 4 | letters instead of a number | | | |
| 5 | empty input | | | |

Stuck on a concept (e.g. how try/except works, how to loop over a list of dicts)? Ask me to **explain it with a
different example**. I'll teach it, and you write your own version.
