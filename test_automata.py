"""Unit tests for the CS311 Phase 2 NFA-to-DFA subset-construction program."""

import os
import sys
import unittest

# Ensure project root is on sys.path so `import main` works from any directory.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from main import (
    format_state_set,
    get_sample_nfa,
    move,
    nfa_accepts,
    nfa_to_dfa,
    test_string,
)


class TestNFAtoDFA(unittest.TestCase):
    """Test subset construction, transition handling, and language equivalence."""

    def setUp(self):
        self.nfa = get_sample_nfa()
        self.dfa = nfa_to_dfa(self.nfa)

    def test_move_function(self):
        """Verify move() computes all reachable NFA states for a given set and symbol."""
        self.assertEqual(
            move({"q0"}, "0", self.nfa["transitions"]),
            frozenset({"q0", "q1"}),
        )
        self.assertEqual(
            move({"q0"}, "1", self.nfa["transitions"]),
            frozenset(),
        )
        self.assertEqual(
            move({"q0", "q1"}, "1", self.nfa["transitions"]),
            frozenset({"q2"}),
        )

    def test_dfa_structure_and_dead_state(self):
        """Verify DFA start state, accepting state, and transitions reaching the empty set."""
        expected_states = {
            frozenset({"q0"}),
            frozenset({"q0", "q1"}),
            frozenset({"q2"}),
            frozenset(),
        }
        self.assertEqual(set(self.dfa["states"]), expected_states)
        self.assertEqual(self.dfa["start_state"], frozenset({"q0"}))
        self.assertEqual(self.dfa["accept_states"], {frozenset({"q2"})})

        # Transitions that reach the empty set (dead state)
        self.assertEqual(
            self.dfa["transitions"][(frozenset({"q0"}), "1")],
            frozenset(),
        )
        self.assertEqual(
            self.dfa["transitions"][(frozenset({"q2"}), "0")],
            frozenset(),
        )
        self.assertEqual(
            self.dfa["transitions"][(frozenset(), "0")],
            frozenset(),
        )
        self.assertEqual(
            self.dfa["transitions"][(frozenset(), "1")],
            frozenset(),
        )

    def test_accepted_strings(self):
        """Verify strings matching 0+1 are accepted by the DFA."""
        for s in ["01", "001", "0001", "00001"]:
            accepted, message = test_string(self.dfa, s)
            self.assertTrue(accepted, f"Expected {s!r} to be accepted, got: {message}")

    def test_rejected_strings(self):
        """Verify strings outside 0+1 are rejected by the DFA."""
        for s in ["0", "00", "1", "10", "010", "011", "101"]:
            accepted, message = test_string(self.dfa, s)
            self.assertFalse(accepted, f"Expected {s!r} to be rejected, got: {message}")

    def test_empty_string(self):
        """Verify the empty string is rejected (since {q0} is not accepting)."""
        accepted, message = test_string(self.dfa, "")
        self.assertFalse(accepted, f"Expected empty string to be rejected, got: {message}")

    def test_invalid_symbol(self):
        """Verify strings with symbols outside the alphabet are rejected with an error note."""
        accepted, message = test_string(self.dfa, "02")
        self.assertFalse(accepted)
        self.assertIn("invalid symbol", message.lower())

        accepted2, message2 = test_string(self.dfa, "a")
        self.assertFalse(accepted2)
        self.assertIn("invalid symbol", message2.lower())

    def test_dead_state_transition_on_string(self):
        """Verify a string transitioning into {} stays rejected."""
        accepted, message = test_string(self.dfa, "101")
        self.assertFalse(accepted)
        self.assertIn("ended at {}", message)

    def test_dfa_matches_nfa_language(self):
        """Verify DFA and NFA agree on all binary strings of length 0 through 4."""
        test_strings = [""]
        for length in range(1, 5):
            for number in range(2 ** length):
                binary_str = format(number, f"0{length}b")
                test_strings.append(binary_str)

        # Also include invalid-symbol strings
        test_strings.extend(["2", "0a1"])

        for s in test_strings:
            dfa_result, _ = test_string(self.dfa, s)
            nfa_result = nfa_accepts(self.nfa, s)
            self.assertEqual(
                dfa_result,
                nfa_result,
                f"Mismatch on {s!r}: DFA={dfa_result}, NFA={nfa_result}",
            )

    def test_format_state_set(self):
        """Verify readable formatting of state sets including the empty set."""
        self.assertEqual(format_state_set(frozenset()), "{}")
        self.assertEqual(format_state_set(frozenset({"q1", "q0"})), "{q0, q1}")


if __name__ == "__main__":
    unittest.main()
