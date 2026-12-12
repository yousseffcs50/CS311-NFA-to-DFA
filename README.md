# CS311 Phase 2 – NFA to DFA Conversion (Subset Construction) with Visualization

**Student Name:** Youssef Elsayed Shaaban Elsayed  
**Student ID:** 24030325  
**Course:** CS311 – Introduction to Theoretical Computer Science  

---

## Project Description

This project is a simple, beginner-friendly Python command-line program that converts a Nondeterministic Finite Automaton (NFA) without epsilon ($\varepsilon$) transitions into an equivalent Deterministic Finite Automaton (DFA) using the standard **subset-construction** method. It displays each conversion step clearly, prints the final DFA transition table with start and accepting states, and allows testing input strings against the resulting DFA.

> **Important Note:** This is a simplified Python educational implementation of standard subset construction inspired by the research paper's educational visualization goal. It is **not** the original FSM software tool described in the paper, and the paper does not introduce a new NFA-to-DFA conversion algorithm.

---

## Research Paper Reference

- **Title:** Nondeterministic to Deterministic Finite-State Machine Visualization: Implementation and Evaluation
- **Authors:** Marco T. Morazán and Tijana Minić
- **Year:** 2024
- **Conference:** ACM ITiCSE 2024 (pp. 262–268)
- **DOI:** https://doi.org/10.1145/3649217.3653641

---

## Project Objectives

1. Accept an NFA definition (either the built-in demonstration NFA or a custom user-defined NFA).
2. Convert the NFA into an equivalent DFA using the standard subset-construction algorithm.
3. Display each conversion step clearly (current DFA state-set, input symbol, reached NFA states, and whether a state-set is new or already created).
4. Print the resulting DFA transition table in a readable format, including any dead/empty state (`{}`).
5. Clearly identify the DFA start state and accepting states.
6. Test input strings on the resulting DFA and verify that the DFA accepts the same language as the original NFA.

---

## NFA and DFA in Simple Words

- **NFA (Nondeterministic Finite Automaton):** A state machine where, from one state and one input symbol, there can be zero, one, or multiple possible next states. A string is accepted if at least one possible path ends in an accepting state.
- **DFA (Deterministic Finite Automaton):** A state machine where, from every state and every alphabet symbol, there is **exactly one** next state. Because there is no branching, a string follows a single deterministic path.

---

## How Subset Construction Works

Subset construction builds a DFA whose states correspond to **sets of NFA states**:

1. Start from the set containing only the NFA's initial state: `{q0}`.
2. For each unprocessed DFA state-set and each symbol in the alphabet, compute all NFA states reachable from any state in that set using `move(states, symbol, transitions)`.
3. Treat each unique set of NFA states as one DFA state. If the reachable set has not been seen before, create a new DFA state-set and add it to the queue.
4. If no NFA states are reachable, the empty set `{}` is treated as a **dead state** (trap state) so the DFA transition table is complete.
5. Repeat until no new DFA state-sets are discovered.
6. Mark any DFA state-set as **accepting** if it contains at least one NFA accepting state.

---

## Project Structure

```text
CS311-NFA-to-DFA/
│
├── main.py
├── README.md
├── DISCUSSION_GUIDE.md
├── requirements.txt
├── tests/
│   └── test_automata.py
├── examples/
│   └── sample_output.txt
└── paper/
    └── paper_reference.txt
```

---

## How to Run the Program

Make sure Python 3 is installed (no external libraries are needed; see `requirements.txt`).

Run interactively (choose the built-in sample NFA or enter your own):

```bash
python main.py
```

Or run the built-in demonstration directly without prompts:

```bash
python main.py --demo
```

---

## How to Run the Tests

Run all unit tests using Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests -v
```

---

## Sample Output

Below is the exact output produced by `python main.py --demo` (also saved in `examples/sample_output.txt`):

```text
CS311 Phase 2: NFA to DFA Subset-Construction Visualizer
========================================================

=== Original NFA Definition ===
States (Q)         : q0, q1, q2
Alphabet (Sigma)   : 0, 1
Start State (q0)   : q0
Accept States (F)  : {q2}
Transitions (delta):
  delta(q0, 0) -> {q0, q1}
  delta(q0, 1) -> {}
  delta(q1, 0) -> {}
  delta(q1, 1) -> {q2}
  delta(q2, 0) -> {}
  delta(q2, 1) -> {}

=== Subset Construction Steps ===
Initial DFA state-set from NFA start state: {q0}
Step 1: From {q0} on symbol '0' -> reached NFA states {q0, q1} [NEW DFA state-set created]
Step 2: From {q0} on symbol '1' -> reached NFA states {} [NEW DFA state-set created | dead/empty state]
Step 3: From {q0, q1} on symbol '0' -> reached NFA states {q0, q1} [ALREADY CREATED]
Step 4: From {q0, q1} on symbol '1' -> reached NFA states {q2} [NEW DFA state-set created | accepting]
Step 5: From {} on symbol '0' -> reached NFA states {} [ALREADY CREATED]
Step 6: From {} on symbol '1' -> reached NFA states {} [ALREADY CREATED]
Step 7: From {q2} on symbol '0' -> reached NFA states {} [ALREADY CREATED]
Step 8: From {q2} on symbol '1' -> reached NFA states {} [ALREADY CREATED]

=== Resulting DFA Summary ===
DFA States      : {q0}, {q0, q1}, {}, {q2}
Start State     : {q0}
Accepting States: {q2}

=== DFA Transition Table ===
DFA State   | 0          | 1     
---------------------------------
-> {q0}     | {q0, q1}   | {}    
{q0, q1}    | {q0, q1}   | {q2}  
{}          | {}         | {}    
* {q2}      | {}         | {}    

Legend: '->' = Start state, '*' = Accepting state, '{}' = Dead (empty) state

=== Testing Strings on the Resulting DFA ===
Input '': REJECTED (ended at {q0}; path: {q0})
Input '0': REJECTED (ended at {q0, q1}; path: {q0} --(0)--> {q0, q1})
Input '1': REJECTED (ended at {}; path: {q0} --(1)--> {})
Input '01': ACCEPTED (ended at {q2}; path: {q0} --(0)--> {q0, q1} --(1)--> {q2})
Input '001': ACCEPTED (ended at {q2}; path: {q0} --(0)--> {q0, q1} --(0)--> {q0, q1} --(1)--> {q2})
Input '0001': ACCEPTED (ended at {q2}; path: {q0} --(0)--> {q0, q1} --(0)--> {q0, q1} --(0)--> {q0, q1} --(1)--> {q2})
Input '010': REJECTED (ended at {}; path: {q0} --(0)--> {q0, q1} --(1)--> {q2} --(0)--> {})
Input '011': REJECTED (ended at {}; path: {q0} --(0)--> {q0, q1} --(1)--> {q2} --(1)--> {})
Input '101': REJECTED (ended at {}; path: {q0} --(1)--> {} --(0)--> {} --(1)--> {})
Input '02': Rejected: invalid symbol '2' not in alphabet ['0', '1'].
```
