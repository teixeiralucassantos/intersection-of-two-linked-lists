"""Finding the node at which two singly linked lists converge
(share the same tail, by node identity, not value equality), built
from scratch via a two-pointer technique that needs neither the
lists' lengths nor any extra storage: switching each pointer to
the *other* list's head exactly once it runs off its own list's
end is what makes both pointers travel the same total distance and
therefore arrive at the intersection point simultaneously."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["ListNode", "get_intersection_node", "to_linked_list"]


@dataclass
class ListNode:
    value: int
    next: "ListNode | None" = None


def to_linked_list(values: list[int], tail: ListNode | None = None) -> ListNode | None:
    head = tail
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def get_intersection_node(head_a: ListNode | None, head_b: ListNode | None) -> ListNode | None:
    """Returns the node at which the two lists starting at
    `head_a` and `head_b` first converge (the same node object, by
    identity), or `None` if they never do.

    Two pointers each walk their own list; when a pointer reaches
    the end of its list, it continues from the *other* list's
    head instead of stopping. If the two lists share a tail of
    length `c` after their own unique prefixes of length `a` and
    `b`, pointer A travels `a + c + b` nodes total (its own prefix,
    the shared tail, then B's prefix) by the time it reaches the
    intersection the second time around, and pointer B travels
    `b + c + a` - the same total distance, so they arrive at the
    intersection node simultaneously regardless of how different
    `a` and `b` are. If the lists never intersect, both pointers
    eventually become `None` together (having each walked the
    other's full length plus their own), which the loop's
    condition also handles correctly.
    """
    if head_a is None or head_b is None:
        return None

    pointer_a, pointer_b = head_a, head_b
    while pointer_a is not pointer_b:
        pointer_a = pointer_a.next if pointer_a is not None else head_b
        pointer_b = pointer_b.next if pointer_b is not None else head_a

    return pointer_a
