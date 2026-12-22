# intersection-of-two-linked-lists

Finding the node at which two singly linked lists converge (share
the same tail, by node identity), built entirely from scratch via
a two-pointer technique needing no extra storage and not even the
lists' lengths.

## Decisions worth knowing

- **Each pointer switches to the *other* list's head exactly once
  it runs off its own list's end**, rather than stopping - this is
  the entire trick: if the lists share a tail of length `c` after
  unique prefixes of length `a` and `b`, pointer A travels
  `a + c + b` total nodes by the second pass, and pointer B travels
  `b + c + a` - the same total distance, so they always arrive at
  the intersection simultaneously regardless of how different `a`
  and `b` are.
- **No length computation or alignment step is needed beforehand**
  - a common alternative approach explicitly measures both lists'
    lengths first and advances the longer list's pointer ahead by
    the difference; the two-pointer switching technique achieves
    the same alignment implicitly, without that separate pass.
- **Intersection means the *same node object*, not equal values**
  - `get_intersection_node` compares by identity (`is`), matching
    the classic problem's convention that two lists "intersect" by
    physically sharing structure, not by coincidentally holding
    the same data.
- **If the lists never intersect, both pointers become `None`
  simultaneously** (having each walked the other's full length
  plus their own), which the loop's exit condition (`pointer_a is
  pointer_b`, true when both are `None`) handles correctly without
  a separate check.

## Usage

```python
from intersection_of_two_linked_lists import get_intersection_node, to_linked_list

shared = to_linked_list([8, 4, 5])
a = to_linked_list([4, 1], shared)
b = to_linked_list([5, 6, 1], shared)
get_intersection_node(a, b) is shared  # True
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a two-pipeline shared-
stage convergence scenario, no-intersection and unequal-prefix-
length cases, degenerate cases, and 150 random configurations of
prefix and shared-tail lengths checked against the exact known
shared node by identity.

- `test_many_random_configurations_find_the_exact_shared_node` is
  the strongest available correctness check - confirming the two-
  pointer technique always converges to the true intersection
  point regardless of how unequal the two prefixes are, verified
  by object identity rather than just value equality.

## Known limitations

- Assumes both inputs are genuine singly linked lists with no
  cycles; a cyclic list would cause the two-pointer walk to loop
  forever rather than terminating, since the "switch to the other
  head" logic relies on each list eventually reaching a real `None`
  end.
- Returns `None` for both "no intersection" and the degenerate
  case of either input list being `None`; a caller needing to
  distinguish these two situations must check the inputs
  separately before calling.
