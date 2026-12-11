
dfa = {
    "q0": {"a": "q1", "b": "q_dead"},
    "q1": {"a": "q_dead", "b": "q2"},
    "q2": {"a": "q3", "b": "q_dead"},
    "q3": {"a": "q3", "b": "q3"},
    "q_dead": {"a": "q_dead", "b": "q_dead"}
}


word = input("Enter a string using a and b: ")


current_state = "q0"


for char in word:
    if char not in ["a", "b"]:
        current_state = "q_dead"
        break

    current_state = dfa[current_state][char]


if current_state == "q3":
    print("Accepted")
else:
    print("Rejected")
