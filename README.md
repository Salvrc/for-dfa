# DFA Prefix String Recognizer

## 1. Project Description

This project implements a **Deterministic Finite Automaton (DFA)** using Python.

The DFA checks whether an input string starts with the required prefix `aba`.

It uses a transition table to move between states according to each character in the input string.

## 2. Project Objectives

- Understand how a DFA works.
- Implement DFA states and transitions using Python.
- Accept strings that start with `aba`.
- Reject strings that do not start with `aba`.

## 3. Technologies Used

- **Programming Language:** Python 3
- **Data Structure:** Dictionary
- **Concept:** Deterministic Finite Automaton (DFA)

## 4. DFA States

| State | Description |
|---|---|
| q0 | Initial state |
| q1 | First character `a` matched |
| q2 | Prefix `ab` matched |
| q3 | Complete prefix `aba` matched (Accepting State) |
| q_dead | Dead state (Rejecting State) |

## 5. Transition Table

| Current State | Input `a` | Input `b` |
|---|---|---|
| q0 | q1 | q_dead |
| q1 | q_dead | q2 |
| q2 | q3 | q_dead |
| q3 | q3 | q3 |
| q_dead | q_dead | q_dead |

## 6. How to Run the Project

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open the project folder in your terminal.
4. Run the Python file:

```bash
python main.py
```

5. Enter a string containing `a` and `b`.
6. The program displays whether the string is accepted or rejected.

## 7. Example Results

| Input | Result |
|---|---|
| `aba` | Accepted |
| `abab` | Accepted |
| `ababba` | Accepted |
| `aab` | Rejected |
| `abb` | Rejected |
| `baab` | Rejected |

## 8. How It Works

1. The DFA starts at the initial state `q0`.
2. It reads the input string one character at a time.
3. The transition table determines the next state.
4. If the final state is `q3`, the string is accepted.
5. Otherwise, the string is rejected.

## 9. Project Scope

This implementation demonstrates the DFA
