# NFA to DFA Converter

class NFA:
    def __init__(self, states, alphabet, transitions, start_state, final_states):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.final_states = final_states


class DFA:
    def __init__(self):
        self.states = []
        self.alphabet = []
        self.transitions = {}
        self.start_state = None
        self.final_states = []


def epsilon_closure(nfa, states):
    stack = []
    closure = []

    for s in states:
        stack.append(s)
        closure.append(s)

    while len(stack) > 0:
        state = stack.pop()

        if (state, 'ε') in nfa.transitions:
            for next_state in nfa.transitions[(state, 'ε')]:
                if next_state not in closure:
                    closure.append(next_state)
                    stack.append(next_state)

    return closure


def move(nfa, states, symbol):
    result = []

    for state in states:
        if (state, symbol) in nfa.transitions:
            for next_state in nfa.transitions[(state, symbol)]:
                if next_state not in result:
                    result.append(next_state)

    return result


def nfa_to_dfa(nfa):
    dfa = DFA()
    dfa.alphabet = nfa.alphabet

    start = epsilon_closure(nfa, [nfa.start_state])
    unmarked_states = [start]
    dfa.states.append(start)
    dfa.start_state = start

    while len(unmarked_states) > 0:
        current = unmarked_states.pop(0)

        for symbol in nfa.alphabet:
            next_states = epsilon_closure(nfa, move(nfa, current, symbol))

            if len(next_states) == 0:
                continue

            if next_states not in dfa.states:
                dfa.states.append(next_states)
                unmarked_states.append(next_states)

            dfa.transitions[(tuple(current), symbol)] = tuple(next_states)

    for state in dfa.states:
        for s in state:
            if s in nfa.final_states:
                dfa.final_states.append(state)
                break

    return dfa


def print_dfa(dfa):
    print("\nDFA States:")
    for s in dfa.states:
        print(s)

    print("\nStart State:")
    print(dfa.start_state)

    print("\nFinal States:")
    for s in dfa.final_states:
        print(s)

    print("\nTransitions:")
    for key in dfa.transitions:
        print(key, "->", dfa.transitions[key])


# User Input Section

def get_user_input():
    print("Enter states (comma separated):")
    states = input().split(',')

    print("Enter alphabet (comma separated):")
    alphabet = input().split(',')

    print("Enter start state:")
    start_state = input().strip()

    print("Enter final states (comma separated):")
    final_states = input().split(',')

    print("Enter number of transitions:")
    n = int(input())

    transitions = {}

    print("Enter transitions in format: state symbol next_state1,next_state2")
    print("Example: q0 a q0,q1")

    for i in range(n):
        parts = input().split()

        state = parts[0]
        symbol = parts[1]
        next_states = parts[2].split(',')

        transitions[(state, symbol)] = []

        for ns in next_states:
            transitions[(state, symbol)].append(ns)

    return NFA(states, alphabet, transitions, start_state, final_states)


# MAIN

nfa = get_user_input()
dfa = nfa_to_dfa(nfa)
print_dfa(dfa)