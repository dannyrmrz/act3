from build_syntax_tree import build_identifier_tree
from followpos import compute_functions
from dfa_from_followpos import DFAFromFollowpos

def collect_positions(node, mapping):
    if node is None:
        return
    if node.position is not None:
        mapping[node.position] = node.symbol
    collect_positions(node.left, mapping)
    collect_positions(node.right, mapping)

def main():
    followpos = {}
    root = build_identifier_tree()

    compute_functions(root, followpos)

    pos_to_symbol = {}
    collect_positions(root, pos_to_symbol)

    dfa_builder = DFAFromFollowpos(
        start_state=root.firstpos,
        followpos=followpos,
        symbols={"a", "b", "_", "0", "1"},
        end_position=9
    )

    states, transitions, accepting = dfa_builder.build(pos_to_symbol)

    print("=== ESTADOS DEL DFA ===")
    for i, s in enumerate(states):
        print(f"S{i}: {set(s)}")

    print("\n=== TRANSICIONES ===")
    for (s, c), t in transitions.items():
        print(f"{set(s)} --{c}--> {set(t)}")

    print("\n=== ESTADOS DE ACEPTACIÓN ===")
    for s in accepting:
        print(set(s))

if __name__ == "__main__":
    main()
