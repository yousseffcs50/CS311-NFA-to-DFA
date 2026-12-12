"""CS311 Phase 2 - NFA to DFA Conversion (Subset Construction) with Visualization.

Student: Youssef Elsayed Shaaban Elsayed (ID: 24030325)
Course: CS311 - Introduction to Theoretical Computer Science

Note: This is a simple Python educational implementation of the standard
subset-construction algorithm with step-by-step text visualization, inspired
by the educational goal of Morazan and Minic (ITiCSE 2024). It is not the
original FSM software tool from the paper.
"""

import sys


def format_state_set(state_set):
    """Format a set or frozenset of NFA states as a readable string."""
    if not state_set:
        return "{}"
    ordered = sorted(state_set)
    return "{" + ", ".join(ordered) + "}"


def get_sample_nfa():
    """Return a small sample NFA (without epsilon transitions) over {'0', '1'}.

    Language accepted: strings of one or more '0's followed by a single '1' (0+1).
    Nondeterminism occurs at (q0, '0') -> {q0, q1}.
    Transitions that lead to {} (dead state) also occur, such as (q0, '1') -> {}.
    """
    return {
        "states": ["q0", "q1", "q2"],
        "alphabet": ["0", "1"],
        "transitions": {
            ("q0", "0"): {"q0", "q1"},
            ("q1", "1"): {"q2"},
        },
        "start_state": "q0",
        "accept_states": {"q2"},
    }


def get_nfa_input():
    """Let the user choose the built-in sample NFA or enter a custom NFA."""
    print("Choose NFA input mode:")
    print("  1. Use built-in demonstration NFA (default)")
    print("  2. Enter a custom NFA")

    try:
        choice = input("Enter choice (1 or 2, press Enter for 1): ").strip()
    except EOFError:
        return get_sample_nfa()

    if choice in ("", "1"):
        return get_sample_nfa()

    if choice != "2":
        print("Unrecognized choice. Using built-in demonstration NFA.")
        return get_sample_nfa()

    print("\n--- Enter Custom NFA (without epsilon transitions) ---")
    states_raw = input("Enter states separated by spaces (e.g., q0 q1 q2): ").strip()
    states = states_raw.split()
    while not states:
        print("You must enter at least one state.")
        states = input("Enter states separated by spaces: ").strip().split()

    alphabet_raw = input("Enter alphabet symbols separated by spaces (e.g., 0 1): ").strip()
    alphabet = alphabet_raw.split()
    while not alphabet:
        print("You must enter at least one alphabet symbol.")
        alphabet = input("Enter alphabet symbols separated by spaces: ").strip().split()

    start_state = input("Enter the start state (e.g., q0): ").strip()
    while start_state not in states:
        print(f"Start state '{start_state}' must be one of {states}.")
        start_state = input("Enter the start state: ").strip()

    accept_raw = input("Enter accepting states separated by spaces (e.g., q2): ").strip()
    accept_states = set(accept_raw.split())
    while not accept_states.issubset(set(states)):
        print(f"Accepting states must be a subset of {states}.")
        accept_raw = input("Enter accepting states separated by spaces: ").strip()
        accept_states = set(accept_raw.split())

    print("\nEnter transitions as: current_state symbol next_state1,next_state2")
    print("Example: q0 0 q0,q1")
    print("Type 'done' when finished.")

    transitions = {}
    while True:
        line = input("Transition (or 'done'): ").strip()
        if line.lower() == "done":
            break
        parts = line.split()
        if len(parts) != 3:
            print("Invalid format. Please enter: state symbol next1,next2")
            continue

        src, symbol, targets_raw = parts
        if src not in states:
            print(f"Unknown state '{src}'. Valid states: {states}")
            continue
        if symbol not in alphabet:
            print(f"Unknown symbol '{symbol}'. Valid alphabet: {alphabet}")
            continue

        targets = set()
        valid_targets = True
        for target in targets_raw.split(","):
            target = target.strip()
            if target not in states:
                print(f"Unknown target state '{target}'. Valid states: {states}")
                valid_targets = False
                break
            targets.add(target)

        if not valid_targets:
            continue

        key = (src, symbol)
        if key not in transitions:
            transitions[key] = set()
        transitions[key].update(targets)

    return {
        "states": states,
        "alphabet": alphabet,
        "transitions": transitions,
        "start_state": start_state,
        "accept_states": accept_states,
    }


def move(states, symbol, transitions):
    """Return a frozenset of all NFA states reachable from `states` on `symbol`."""
    reachable = set()
    for state in states:
        next_states = transitions.get((state, symbol), set())
        reachable.update(next_states)
    return frozenset(reachable)


def nfa_to_dfa(nfa):
    """Convert an NFA (without epsilon transitions) to an equivalent DFA.

    Uses the standard subset-construction algorithm:
    - Start from the set containing only the NFA start state.
    - For each discovered DFA state-set and each input symbol, compute move().
    - Treat each unique set of NFA states as one DFA state (including {} as dead state).
    - Mark a DFA state as accepting if it contains at least one NFA accept state.
    """
    start_set = frozenset([nfa["start_state"]])

    dfa_states = [start_set]
    visited = {start_set}
    queue = [start_set]
    dfa_transitions = {}
    dfa_accept_states = set()

    if any(state in nfa["accept_states"] for state in start_set):
        dfa_accept_states.add(start_set)

    steps = []

    while queue:
        current_set = queue.pop(0)

        for symbol in nfa["alphabet"]:
            next_set = move(current_set, symbol, nfa["transitions"])
            is_new = next_set not in visited

            if is_new:
                visited.add(next_set)
                dfa_states.append(next_set)
                queue.append(next_set)
                if any(state in nfa["accept_states"] for state in next_set):
                    dfa_accept_states.add(next_set)

            dfa_transitions[(current_set, symbol)] = next_set

            steps.append({
                "current_set": current_set,
                "symbol": symbol,
                "next_set": next_set,
                "is_new": is_new,
                "is_accepting": next_set in dfa_accept_states,
                "is_dead": len(next_set) == 0,
            })

    return {
        "states": dfa_states,
        "alphabet": list(nfa["alphabet"]),
        "transitions": dfa_transitions,
        "start_state": start_set,
        "accept_states": dfa_accept_states,
        "steps": steps,
    }


def display_nfa(nfa):
    """Print the input NFA definition clearly."""
    print("\n=== Original NFA Definition ===")
    print(f"States (Q)         : {', '.join(nfa['states'])}")
    print(f"Alphabet (Sigma)   : {', '.join(nfa['alphabet'])}")
    print(f"Start State (q0)   : {nfa['start_state']}")
    print(f"Accept States (F)  : {format_state_set(nfa['accept_states'])}")
    print("Transitions (delta):")
    for state in nfa["states"]:
        for symbol in nfa["alphabet"]:
            targets = nfa["transitions"].get((state, symbol), set())
            print(f"  delta({state}, {symbol}) -> {format_state_set(targets)}")


def display_steps(steps, start_state, accept_states):
    """Display each subset-construction step in a beginner-friendly format."""
    print("\n=== Subset Construction Steps ===")
    start_label = format_state_set(start_state)
    start_note = " (Accepting)" if start_state in accept_states else ""
    print(f"Initial DFA state-set from NFA start state: {start_label}{start_note}")

    for index, step in enumerate(steps, start=1):
        current_str = format_state_set(step["current_set"])
        next_str = format_state_set(step["next_set"])
        symbol = step["symbol"]

        if step["is_new"]:
            tags = ["NEW DFA state-set created"]
            if step["is_dead"]:
                tags.append("dead/empty state")
            if step["is_accepting"]:
                tags.append("accepting")
            status = " | ".join(tags)
        else:
            status = "ALREADY CREATED"

        print(
            f"Step {index}: From {current_str} on symbol '{symbol}' "
            f"-> reached NFA states {next_str} [{status}]"
        )


def display_transition_table(dfa):
    """Display the resulting DFA states, start/accepting roles, and transition table."""
    print("\n=== Resulting DFA Summary ===")
    print(f"DFA States      : {', '.join(format_state_set(s) for s in dfa['states'])}")
    print(f"Start State     : {format_state_set(dfa['start_state'])}")
    accept_list = [format_state_set(s) for s in dfa["states"] if s in dfa["accept_states"]]
    print(f"Accepting States: {', '.join(accept_list) if accept_list else 'None'}")

    print("\n=== DFA Transition Table ===")
    alphabet = dfa["alphabet"]

    # Build display labels with -> for start state and * for accepting states
    row_labels = {}
    for state_set in dfa["states"]:
        prefix = ""
        if state_set == dfa["start_state"]:
            prefix += "->"
        if state_set in dfa["accept_states"]:
            prefix += "*"
        label = f"{prefix} {format_state_set(state_set)}".strip()
        row_labels[state_set] = label

    state_col_width = max(len("DFA State"), max(len(lbl) for lbl in row_labels.values())) + 2
    sym_col_widths = {}
    for symbol in alphabet:
        max_target = max(
            len(format_state_set(dfa["transitions"][(s, symbol)]))
            for s in dfa["states"]
        )
        sym_col_widths[symbol] = max(len(symbol), max_target) + 2

    header = f"{'DFA State':<{state_col_width}}"
    for symbol in alphabet:
        header += f" | {symbol:<{sym_col_widths[symbol]}}"
    print(header)
    print("-" * len(header))

    for state_set in dfa["states"]:
        row = f"{row_labels[state_set]:<{state_col_width}}"
        for symbol in alphabet:
            target = dfa["transitions"][(state_set, symbol)]
            row += f" | {format_state_set(target):<{sym_col_widths[symbol]}}"
        print(row)

    print("\nLegend: '->' = Start state, '*' = Accepting state, '{}' = Dead (empty) state")


def test_string(dfa, input_string, show_trace=False):
    """Test whether `input_string` is accepted by the DFA.

    Returns (accepted: bool, message: str).
    """
    current_state = dfa["start_state"]
    trace = [format_state_set(current_state)]

    for symbol in input_string:
        if symbol not in dfa["alphabet"]:
            message = f"Rejected: invalid symbol '{symbol}' not in alphabet {dfa['alphabet']}."
            if show_trace:
                print(f"Input {repr(input_string)}: {message}")
            return False, message

        current_state = dfa["transitions"][(current_state, symbol)]
        trace.append(f"--({symbol})--> {format_state_set(current_state)}")

    accepted = current_state in dfa["accept_states"]
    verdict = "ACCEPTED" if accepted else "REJECTED"
    path_str = " ".join(trace)
    message = f"{verdict} (ended at {format_state_set(current_state)}; path: {path_str})"

    if show_trace:
        print(f"Input {repr(input_string)}: {message}")

    return accepted, message


def nfa_accepts(nfa, input_string):
    """Simulate the NFA directly to check whether it accepts `input_string`."""
    current_states = frozenset([nfa["start_state"]])
    for symbol in input_string:
        if symbol not in nfa["alphabet"]:
            return False
        current_states = move(current_states, symbol, nfa["transitions"])
    return any(state in nfa["accept_states"] for state in current_states)


def main():
    """Run NFA-to-DFA conversion, display visualization, and test strings."""
    print("CS311 Phase 2: NFA to DFA Subset-Construction Visualizer")
    print("=" * 56)

    if "--demo" in sys.argv:
        nfa = get_sample_nfa()
    else:
        nfa = get_nfa_input()

    display_nfa(nfa)
    dfa = nfa_to_dfa(nfa)
    display_steps(dfa["steps"], dfa["start_state"], dfa["accept_states"])
    display_transition_table(dfa)

    print("\n=== Testing Strings on the Resulting DFA ===")
    if nfa == get_sample_nfa():
        sample_tests = ["", "0", "1", "01", "001", "0001", "010", "011", "101", "02"]
    else:
        sample_tests = ["", nfa["alphabet"][0], nfa["alphabet"][0] * 2]
    for test_str in sample_tests:
        test_string(dfa, test_str, show_trace=True)

    if "--demo" not in sys.argv:
        print("\nYou can test additional strings (press Enter with empty line or type 'quit' to exit):")
        while True:
            try:
                user_str = input("Test string (type 'empty' for \"\", 'quit' to exit): ")
            except EOFError:
                break
            if user_str.lower() == "quit" or user_str == "":
                break
            if user_str.lower() == "empty":
                user_str = ""
            test_string(dfa, user_str, show_trace=True)


if __name__ == "__main__":
    main()
