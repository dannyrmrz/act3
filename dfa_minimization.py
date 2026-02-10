def minimize_dfa(states, accepting_states, transitions):
    accepting = set(accepting_states)
    non_accepting = set(states) - accepting

    partitions = [accepting, non_accepting]
    changed = True

    while changed:
        changed = False
        new_partitions = []

        for group in partitions:
            blocks = {}
            for state in group:
                signature = tuple(
                    next(
                        (i for i, p in enumerate(partitions)
                         if transitions.get((state, c)) in p),
                        None
                    )
                    for c in ["a", "b", "_", "0", "1"]
                )
                blocks.setdefault(signature, set()).add(state)

            if len(blocks) > 1:
                changed = True
                new_partitions.extend(blocks.values())
            else:
                new_partitions.append(group)

        partitions = new_partitions

    return partitions
