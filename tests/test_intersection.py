import random

from intersection_of_two_linked_lists import ListNode, get_intersection_node, to_linked_list


class TestGetIntersectionNode:
    def test_two_lists_sharing_a_tail(self):
        shared = to_linked_list([8, 4, 5])
        a = to_linked_list([4, 1], shared)
        b = to_linked_list([5, 6, 1], shared)
        assert get_intersection_node(a, b) is shared

    def test_two_lists_with_no_intersection(self):
        a = to_linked_list([1, 2, 3])
        b = to_linked_list([4, 5])
        assert get_intersection_node(a, b) is None

    def test_one_list_is_none(self):
        assert get_intersection_node(None, to_linked_list([1])) is None
        assert get_intersection_node(to_linked_list([1]), None) is None

    def test_a_list_intersecting_with_itself(self):
        node = ListNode(9)
        assert get_intersection_node(node, node) is node

    def test_unequal_length_prefixes_before_the_shared_tail(self):
        shared = to_linked_list([100])
        a = to_linked_list([1, 2, 3, 4, 5], shared)
        b = to_linked_list([9], shared)
        assert get_intersection_node(a, b) is shared


class TestRandomStressWithKnownSharedTail:
    def test_many_random_configurations_find_the_exact_shared_node(self):
        """The core correctness property: for randomly generated
        prefix lengths on each list and a randomly generated
        shared-tail length, the function must return exactly the
        same node object that was used to build the shared tail
        (identity, not just equal values) - confirming the two-
        pointer "switch to the other list's head" technique always
        converges to the true intersection point regardless of how
        unequal the two prefixes are."""
        rng = random.Random(1)
        for _ in range(150):
            shared_len = rng.randint(0, 5)
            shared_values = [rng.randint(0, 100) for _ in range(shared_len)]
            shared_list = to_linked_list(shared_values) if shared_len > 0 else None

            a_len = rng.randint(0, 5)
            b_len = rng.randint(0, 5)
            list_a = to_linked_list([rng.randint(0, 100) for _ in range(a_len)], shared_list)
            list_b = to_linked_list([rng.randint(0, 100) for _ in range(b_len)], shared_list)

            got = get_intersection_node(list_a, list_b)
            expected = shared_list if shared_len > 0 else None
            assert got is expected
