import collections
from typing import Dict, Set, Tuple, List

# ==========================================
#       GRAMMAR 1: L=R Grammar
# ==========================================

GRAMMAR_1 = {
    'name': 'L=R Grammar',
    'terminals': ['id', '*', '=', '$'],
    'non_terminals': ['S', 'L', 'R'],
    'rules': {
        1: ('S', 3), # S -> L=R
        2: ('S', 1), # S -> R
        3: ('L', 2), # L -> *R
        4: ('L', 1), # L -> id
        5: ('R', 1)  # R -> L
    },
    'rule_productions': {
        1: 'S -> L=R',
        2: 'S -> R',
        3: 'L -> *R',
        4: 'L -> id',
        5: 'R -> L'
    },
    'lr1_states': {
        0: {("S' -> S", 0, '$'),
            ("S -> L=R", 0, '$'),
            ("S -> R", 0, '$'),
            ("L -> *R", 0, '$'), ("L -> *R", 0, '='), 
            ("L -> id", 0, '$'),
            ("L -> id", 0, '='),
            ("R -> L", 0, '$'), ("R -> L", 0, '=')}, #("R -> L", 0, '=')
        1: {("S' -> S", 1, '$')},
        2: {("S -> L=R", 1, '$'), ("R -> L", 1, '$'), #2
            ("R -> L", 1, '='), ("L -> *R", 0, '$'),
            ("L -> *R", 0, '='), ("L -> id", 0, '$'), 
            ("L -> id", 0, '=')},
        3: {("S -> R", 1, '$')},
        4: {("L -> *R", 1, '$'), ("L -> *R", 1, '='), ("R -> L", 0, '$'), 
            ("R -> L", 0, '='), ("L -> *R", 0, '$'), ("L -> *R", 0, '='), 
            ("L -> id", 0, '$'), ("L -> id", 0, '=')},
        5: {("L -> id", 1, '$'), ("L -> id", 1, '=')},
        6: {("S -> L=R", 2, '$'), ("R -> L", 0, '$'), 
            ("L -> *R", 0, '$'),  ("L -> id", 0, '$')},
        7: {("L -> *R", 2, '$'), ("L -> *R", 2, '=')},
        8: {("R -> L", 1, '$'), ("R -> L", 1, '=')},
        9: {("S -> L=R", 3, '$')},
        10: {("R -> L", 1, '$')},
        11: {("L -> *R", 1, '$'), ("R -> L", 0, '$'), 
            ("L -> *R", 0, '$'), ("L -> id", 0, '$')},
        12: {("L -> id", 1, '$')},
        13: {("L -> *R", 2, '$')},
    },
    'lr1_table': {
        0: {'id': 's5', '*': 's4', 'S': '1', 'L': '2', 'R': '3'},
        1: {'$': 'acc'}, 2: {'=': 's6', '$': 'r5'}, 3: {'$': 'r2'},
        4: {'id': 's5', '*': 's4', 'L': '8', 'R': '7'},
        5: {'=': 'r4', '$': 'r4'},
        6: {'id': 's12', '*': 's11', 'L': '10', 'R': '9'},
        7: {'=': 'r3', '$': 'r3'}, 8: {'=': 'r5', '$': 'r5'},
        9: {'$': 'r1'}, 10: {'$': 'r5'},
        11: {'id': 's12', '*': 's11', 'L': '10', 'R': '13'},
        12: {'$': 'r4'}, 13: {'$': 'r3'},
    },
    'test_cases': [
        (['*', 'id', '=', 'id'], True, "Valid: *id=id"),
        (['id', '=', 'id'], True, "Valid: id=id"),
        (['id', 'id'], False, "Invalid: id id"),
    ]
}

# ==========================================
#       GRAMMAR 2: S->CC, C->cC|d Grammar
# ==========================================

GRAMMAR_2 = {
    'name': 'S->CC, C->cC|d Grammar',
    'terminals': ['c', 'd', '$'],
    'non_terminals': ['S', 'C'],
    'rules': {
        1: ('S', 2),  # S -> CC
        2: ('C', 2),  # C -> cC
        3: ('C', 1),  # C -> d
    },
    'rule_productions': {
        1: 'S -> CC',
        2: 'C -> cC',
        3: 'C -> d'
    },
    'lr1_states': {
        0: {("S' -> S", 0, '$'), ("S -> CC", 0, '$'),("C -> cC", 0, 'c'), 
            ("C -> cC", 0, 'd'),("C -> d", 0, 'c'), ("C -> d", 0, 'd')},
        1: {("S' -> S", 1, '$')},
        2: {("S -> CC", 1, '$'), ("C -> cC", 0, '$'), ("C -> d", 0, '$')},
        3: {("C -> cC", 0, 'c'), ("C -> cC", 0, 'd'), ("C -> d", 0, 'c'), 
            ("C -> d", 0, 'd'), ("C -> cC", 1, 'c'), ("C -> cC", 1, 'd')},
        4: {("C -> d", 1, 'c'), ("C -> d", 1, 'd')},
        5: {("S -> CC", 2, '$')},
        6: {("C -> cC", 0, '$'), ("C -> d", 0, '$'), ("C -> cC", 1, '$')},
        7: {("C -> d", 1, '$')},
        8: {("C -> cC", 2, 'c'), ("C -> cC", 2, 'd')},
        9: {("C -> cC", 2, '$')},
    },
    'lr1_table': {
        0: {'c': 's3', 'd': 's4', 'S': '1', 'C': '2'},
        1: {'$': 'acc'},
        2: {'c': 's6', 'd': 's7', 'C': '5'},
        3: {'c': 's3', 'd': 's4', 'C': '8'},
        4: {'c': 'r3', 'd': 'r3'},
        5: {'$': 'r1'},
        6: {'c': 's6', 'd': 's7', 'C': '9'},
        7: {'$': 'r3'},
        8: {'c': 'r2', 'd': 'r2'},
        9: {'$': 'r2'},
    },
    'test_cases': [
        (['d', 'd'], True, "Valid: dd"),
        (['c', 'd', 'd'], True, "Valid: cdd"),
        (['d', 'c', 'd'], True, "Valid: dcd"),
        (['c', 'c', 'd', 'd'], True, "Valid: ccdd"),
        (['d'], False, "Invalid: d"),
    ]
}


# ==========================================
#       GRAMMAR 3: AaAb | BbBa Grammar
# ==========================================

GRAMMAR_3 = {
    'name': 'AaAb | BbBa Grammar',
    'terminals': ['a', 'b', '$'],
    'non_terminals': ['S', 'A', 'B'],
    'rules': {
        1: ('S', 4), 2: ('S', 4), 3: ('A', 0), 4: ('B', 0)
    },
    'rule_productions': {
        1: 'S -> AaAb',
        2: 'S -> BbBa',
        3: 'A -> ε',
        4: 'B -> ε'
    },
    'lr1_states': {
        0: {("S' -> S", 0, '$'), ("S -> AaAb", 0, '$'), ("S -> BbBa", 0, '$'), 
            ("A -> ", 0, 'a'), ("B -> ", 0, 'b')},
        1: {("S' -> S", 1, '$')},
        2: {("S -> AaAb", 1, '$')},
        3: {("S -> BbBa", 1, '$')},
        4: {("S -> AaAb", 2, '$'), ("A -> ", 0, 'b')},
        5: {("S -> BbBa", 2, '$'), ("B -> ", 0, 'a')},
        6: {("S -> AaAb", 3, '$')},
        7: {("S -> BbBa", 3, '$')},
        8: {("S -> AaAb", 4, '$')},
        9: {("S -> BbBa", 4, '$')},
    },
    'lr1_table': {
        0: {'a': 'r3', 'b': 'r4', 'S': '1', 'A': '2', 'B': '3'},
        1: {'$': 'acc'},
        2: {'a': 's4'},
        3: {'b': 's5'},
        4: {'b': 'r3', 'A': '6'},
        5: {'a': 'r4', 'B': '7'},
        6: {'b': 's8'},
        7: {'a': 's9'},
        8: {'$': 'r1'},
        9: {'$': 'r2'},
    },
    'test_cases': [
        (['a', 'b'], True, "Valid: ab"),
        (['b', 'a'], True, "Valid: ba"),
        (['a', 'a', 'b'], False, "Invalid: aab"),
    ]
}


# ==========================================
#       GRAMMAR conf: with conflict
# ==========================================

GRAMMAR_conf = {
    'name': 'S -> a A c | a B d | b A | b B c  ,A -> z, B -> z',
    'terminals': ['a', 'b', 'z', 'c', 'd', '$'],
    'non_terminals': ['S', 'A', 'B'],
    'rules': {
        1: ('S', 3),  # S -> a A c
        2: ('S', 3),  # S -> a B d
        3: ('S', 2),  # S -> b A
        4: ('S', 3),  # S -> b B c
        5: ('A', 1),  # A -> z
        6: ('B', 1)   # B -> z
    },
    'rule_productions': {
        1: 'S -> aAc',
        2: 'S -> aBd',
        3: 'S -> bA',
        4: 'S -> bBc',
        5: 'A -> z',
        6: 'B -> z'
    },
    'lr1_states': {
        0: { ("S' -> S", 0, '$'), ("S -> a A c", 0, '$'), ("S -> a B d", 0, '$'), ("S -> b A", 0, '$'), ("S -> b B c", 0, '$')},
        1: { ("S -> a A c", 1, '$'), ("S -> a B d", 1, '$'), ("A -> z", 0, 'c'), ("B -> z", 0, 'd')},
        2: { ("S -> b A", 1, '$'), ("S -> b B c", 1, '$'), ("A -> z", 0, '$'), ("B -> z", 0, 'c') },
        3: { ("S' -> S", 1, '$') },
        4: { ("S -> a A c", 2, '$') },
        5: { ("S -> a B d", 2, '$')},
        6: { ("A -> z", 1, 'c'), ("B -> z", 1, 'd')},
        7: { ("S -> b A", 2, '$')},
        8: { ("S -> b B c", 2, '$')},
        9: { ("A -> z", 1, '$'), ("B -> z", 1, 'c')},
        10: { ("S -> a A c", 3, '$') },
        11: { ("S -> a B d", 3, '$') },
        12: {("S -> b B c", 3, '$')}
    },
    'lr1_table': {
        0: {'a': 's1', 'b': 's2', 'S': '3'},
        1: {'z': 's6', 'A': '4', 'B': '5'},
        2: {'z': 's9', 'A': '7', 'B': '8'},
        3: {'$': 'acc'},
        4: {'c': 's10'},
        5: {'d': 's11'},
        6: {'c': 'r5', 'd': 'r6'},
        7: {'$': 'r3'},
        8: {'c': 's12'},
        9: {'$': 'r5', 'c': 'r6'},
        10: {'$': 'r1'},
        11: {'$': 'r2'},
        12: {'$': 'r4'}
    },
    'test_cases': [
        (['a', 'z', 'c'], True,  "Valid: a z c  (S -> a A c)"),
        (['a', 'z', 'd'], True,  "Valid: a z d  (S -> a B d)"),
        (['b', 'z'],     True,  "Valid: b z    (S -> b A)"),
        (['b', 'z', 'c'], True, "Valid: b z c  (S -> b B c)"),
        (['z', 'z'],    False,  "Invalid: z z")
    ]
}

# ==========================================
#              LR1 Item Class
# ==========================================

class LR1_Item:
    def __init__(self, rule_str: str, dot: int, lookahead: str):
        self.rule_str = rule_str.strip()
        self.dot = int(dot)
        self.lookahead = lookahead.strip()
        lhs, rhs = self.rule_str.split('->')
        self.lhs = lhs.strip()
        rhs_text = rhs.strip()
        
        if rhs_text == '' or rhs_text == 'ε':
            self.rhs = ()
        elif ' ' in rhs_text:
            self.rhs = tuple([t for t in rhs_text.split() if t])
        else:
            tmp = rhs_text.replace('id', ' id ')
            self.rhs = tuple([t for t in tmp.split() if t])

    def core(self):
        return (self.lhs, self.rhs, self.dot)

    def __hash__(self):
        return hash((self.rule_str, self.dot, self.lookahead))

    def __eq__(self, other):
        return isinstance(other, LR1_Item) and \
               (self.rule_str, self.dot, self.lookahead) == \
               (other.rule_str, other.dot, other.lookahead)

    def __repr__(self):
        rhs_list = list(self.rhs) if self.rhs else ['ε']
        if self.rhs:
            rhs_list.insert(self.dot, '•')
        else:
            rhs_list = ['•', 'ε'] if self.dot == 0 else ['ε', '•']
        return f"[{self.lhs} -> {' '.join(rhs_list)} , {self.lookahead}]"

def convert_states(raw_states):
    result = {}
    for state_id, items in raw_states.items():
        result[state_id] = set()
        for item in items:
            if isinstance(item, tuple):
                result[state_id].add(LR1_Item(item[0], item[1], item[2]))
            else:
                result[state_id].add(item)
    return result

# ==========================================
#        LALR TABLE GENERATION
# ==========================================

def merge_by_core_auto(lr1_states):
    cores = {}
    for sid, items in lr1_states.items():
        core = frozenset(it.core() for it in items)
        cores.setdefault(core, []).append(sid)

    lalr_collection = {}
    lr1_to_lalr = {}
    
    print("\n[Merging Process]")
    for core, group in cores.items():
        group_sorted = sorted(group)
        lalr_id = "".join(map(str, group_sorted))
        merged_items = set()
        for sid in group_sorted:
            merged_items |= lr1_states[sid]
            lr1_to_lalr[sid] = lalr_id
        lalr_collection[lalr_id] = merged_items
        if len(group_sorted) > 1:
            print(f"Merging LR1 states {group_sorted} -> LALR state '{lalr_id}'")
    return lalr_collection, lr1_to_lalr

def build_lalr_from_mapping(lalr_collection, lr1_to_lalr, lr1_table, non_terminals):
    """
    Build a merged LALR table from lr1_table using lr1->lalr mapping.
    Returns (final_table, conflicts) where conflicts is a list of tuples describing conflicts.
    """
    accum = collections.defaultdict(lambda: collections.defaultdict(set))
    
    for lr1_state, actions in lr1_table.items():
        if lr1_state not in lr1_to_lalr:
            accum["__MAPPING_ERROR__"][str(lr1_state)].add("mapping_error")
            continue
        lalr_state = lr1_to_lalr[lr1_state]
        for sym, act in actions.items():
            if sym in non_terminals:
                if isinstance(act, int) or (isinstance(act, str) and act.isdigit()):
                    dest = lr1_to_lalr.get(int(act), str(act))
                else:
                    dest = str(act)
                accum[lalr_state][sym].add(str(dest))
            else:
                if isinstance(act, str) and act.startswith('s'):
                    idx = act[1:]
                    next_lalr = lr1_to_lalr.get(int(idx), idx) if idx.isdigit() else idx
                    accum[lalr_state][sym].add(f"s{next_lalr}")
                else:
                    accum[lalr_state][sym].add(str(act))

    final = collections.defaultdict(dict)
    conflicts = []

    for st, mmap in accum.items():
        for sym, aset in mmap.items():
            shifts = sorted([a for a in aset if isinstance(a, str) and a.startswith('s')])
            reduces = sorted([a for a in aset if isinstance(a, str) and (a.startswith('r') or a == 'acc')])

            if len(reduces) > 1:
                conflicts.append(('reduce/reduce', st, sym, reduces))
                final[st][sym] = reduces[0]
            elif shifts and reduces:
                conflicts.append(('shift/reduce', st, sym, shifts[0], reduces[0]))
                final[st][sym] = shifts[0]
            elif shifts:
                final[st][sym] = shifts[0]
            elif reduces:
                final[st][sym] = reduces[0]
            else:
                final[st][sym] = list(aset)[0]

    return final, conflicts

def print_table(table, title, symbols):
    print(f"\n--- {title} ---")
    hdr = "{:<12} | ".format("State") + " | ".join(["{:<6}".format(s) for s in symbols])
    print(hdr)
    print("-" * len(hdr))
    
    try:
        sorted_keys = sorted(table.keys(), key=lambda x: int(x))
    except Exception:
        sorted_keys = sorted(table.keys())

    for s in sorted_keys:
        row = "{:<12} | ".format(str(s))
        for sym in symbols:
            val = table[s].get(sym, '')
            row += "{:<6} | ".format(val)
        print(row)

# ==========================================
#        PARSER IMPLEMENTATION
# ==========================================

def parse_input_string(input_tokens, lalr_table, grammar_rules, rule_productions):
    print(f"\nParsing Input: {' '.join(input_tokens)}")
    print(f"{'STACK':<40} | {'INPUT':<30} | {'ACTION':<20} | {'OUTPUT':<20}")
    print("-" * 120)

    table_str_keys = {str(k): v for k, v in lalr_table.items()}
    stack = ['0']
    tokens = list(input_tokens) + ['$']
    cursor = 0

    while True:
        state = stack[-1]
        lookahead = tokens[cursor]
        
        stack_display = " ".join(stack)
        input_display = " ".join(tokens[cursor:])
        
        if state not in table_str_keys or lookahead not in table_str_keys[state]:
            print(f"{stack_display:<40} | {input_display:<30} | {'ERROR':<20} | {'':<20}")
            print("-" * 120)
            print(" Input Rejected!")
            return False

        action = table_str_keys[state][lookahead]
        output = ""

        if action == 'acc':
            print(f"{stack_display:<40} | {input_display:<30} | {action:<20} | {output:<20}")
            print("-" * 120)
            print(" Input Accepted!")
            return True
        elif action.startswith('s'):
            output = ""
            print(f"{stack_display:<40} | {input_display:<30} | {action:<20} | {output:<20}")
            stack.append(lookahead)
            stack.append(action[1:])
            cursor += 1
        elif action.startswith('r'):
            rule_id = int(action[1:])
            lhs, length = grammar_rules[rule_id]
            
            # Get production string for output
            if rule_id in rule_productions:
                output = rule_productions[rule_id]
            else:
                output = f"{lhs} -> ..."
            
            print(f"{stack_display:<40} | {input_display:<30} | {action:<20} | {output:<20}")
            
            # pop length * 2 entries (symbol,state pairs)
            for _ in range(length * 2):
                if stack: stack.pop()
            top_state = stack[-1]
            goto_row = table_str_keys.get(top_state, {})
            if lhs in goto_row:
                stack.append(lhs)
                stack.append(goto_row[lhs])
            else:
                print(f"Error: No GOTO for state {top_state} and {lhs}")
                print("-" * 120)
                print(" Input Rejected!")
                return False
        else:
            print(f"Unknown action '{action}' encountered. Rejecting.")
            return False

# ==========================================
#        PROCESS GRAMMAR
# ==========================================

def process_grammar(grammar_data):
    print(f"\n{'='*80}")
    print(f"Processing: {grammar_data['name']}")
    print(f"{'='*80}")
    
    lr1_states = convert_states(grammar_data['lr1_states'])
    
    print("\n=== QUESTION 1: LALR TABLE GENERATION ===")
    lalr_coll, lr1_to_lalr = merge_by_core_auto(lr1_states)
    
    final_table, conflicts = build_lalr_from_mapping(
        lalr_coll, lr1_to_lalr, 
        grammar_data['lr1_table'],
        grammar_data['non_terminals']
    )

    if conflicts:
        print("\n CONFLICT(S) detected while building LALR table for grammar:")
        print(f"    -> {grammar_data['name']}")
        for c in conflicts:
            if c[0] == 'reduce/reduce':
                _, st, sym, reduces = c
                print(f"      - [reduce/reduce] in LALR-state '{st}' on symbol '{sym}': reduces = {reduces}")
            elif c[0] == 'shift/reduce':
                _, st, sym, shift, reduce = c
                print(f"      - [shift/reduce] in LALR-state '{st}' on symbol '{sym}': shift={shift}, reduce={reduce}")
            else:
                print(f"      - {c}")
        print("    -> Skipping this grammar and continuing with next.\n")
        return

    symbols = grammar_data['terminals'] + grammar_data['non_terminals']
    print_table(final_table, "FINAL LALR TABLE", symbols)

    print("\n No conflicts found. Proceeding to parsing test cases.")

    print("\n=== QUESTION 2: PARSING TEST CASES ===")
    rule_productions = grammar_data.get('rule_productions', {})
    
    for i, (tokens, expected, description) in enumerate(grammar_data['test_cases'], 1):
        print(f"\n{'─'*120}")
        print(f"Test Case {i}: {description}")
        print(f"{'─'*120}")
        result = parse_input_string(tokens, final_table, grammar_data['rules'], rule_productions)
        if result == expected:
            print(f" Test passed!")
        else:
            print(f" Test failed! Expected: {expected}, Got: {result}")

# ==========================================
#              MAIN EXECUTION
# ==========================================
if __name__ == "__main__":
    process_grammar(GRAMMAR_1)
    process_grammar(GRAMMAR_2)
    process_grammar(GRAMMAR_3)
    process_grammar(GRAMMAR_conf)