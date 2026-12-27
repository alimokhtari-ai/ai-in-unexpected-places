import unittest

from pantry import check


class TestPantry(unittest.TestCase):
    recipe = ["لیمو", "آب"]

    def test_unknown_does_not_invent_a_shopping_list(self):
        self.assertEqual(check(None, self.recipe),
                         {"decision": "ask", "on_hand": None, "to_buy": None})

    def test_empty_means_every_required_item_is_missing(self):
        self.assertEqual(check([], self.recipe),
                         {"decision": "shop", "on_hand": [], "to_buy": self.recipe})

    def test_partial_does_not_assume_water(self):
        self.assertEqual(check(["لیمو"], self.recipe),
                         {"decision": "shop", "on_hand": ["لیمو"], "to_buy": ["آب"]})

    def test_repeated_or_unused_items_do_not_change_the_requirement(self):
        self.assertEqual(check([" آب ", "فلفل", "لیمو"], ["لیمو", "آب", "لیمو"]),
                         {"decision": "ready", "on_hand": self.recipe, "to_buy": []})

    def test_malformed_inputs_are_not_empty(self):
        for stock, recipe in [("", self.recipe), ([" "], self.recipe), ([False], self.recipe),
                              ([], []), (None, None), ({}, self.recipe)]:
            with self.subTest(stock=stock, recipe=recipe), self.assertRaises(ValueError):
                check(stock, recipe)


if __name__ == "__main__":
    unittest.main()
