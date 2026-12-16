"""Юніт-тести для пакета card_game."""
import unittest

from src.card_game.deck import create_deck, shuffle_deck
from src.card_game.dealing import deal_cards


class TestDeck(unittest.TestCase):
    def test_create_deck_size(self):
        self.assertEqual(len(create_deck()), 52)

    def test_create_deck_unique(self):
        deck = create_deck()
        self.assertEqual(len(set(deck)), 52)
        self.assertIn("A♠", deck)
        self.assertIn("10♥", deck)

    def test_shuffle_keeps_cards(self):
        deck = create_deck()
        shuffled = shuffle_deck(deck, seed=1)
        self.assertEqual(sorted(shuffled), sorted(deck))
        self.assertNotEqual(shuffled, deck)

    def test_shuffle_does_not_change_original(self):
        deck = create_deck()
        shuffle_deck(deck, seed=1)
        self.assertEqual(deck, create_deck())

    def test_shuffle_is_reproducible(self):
        deck = create_deck()
        self.assertEqual(shuffle_deck(deck, seed=7), shuffle_deck(deck, seed=7))

    def test_shuffle_wrong_type(self):
        with self.assertRaises(TypeError):
            shuffle_deck("колода")


class TestDealing(unittest.TestCase):
    def test_deal_sizes(self):
        hands, rest = deal_cards(create_deck(), 4, 5)
        self.assertEqual(len(hands), 4)
        self.assertTrue(all(len(h) == 5 for h in hands))
        self.assertEqual(len(rest), 32)

    def test_no_repeated_cards(self):
        hands, rest = deal_cards(create_deck(), 3, 7)
        all_cards = [c for h in hands for c in h] + rest
        self.assertEqual(sorted(all_cards), sorted(create_deck()))

    def test_zero_cards(self):
        hands, rest = deal_cards(create_deck(), 2, 0)
        self.assertEqual(hands, [[], []])
        self.assertEqual(len(rest), 52)

    def test_not_enough_cards(self):
        with self.assertRaises(ValueError):
            deal_cards(create_deck(), 10, 6)

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            deal_cards(create_deck(), 0, 5)
        with self.assertRaises(ValueError):
            deal_cards(create_deck(), 2, -1)

    def test_wrong_types(self):
        with self.assertRaises(TypeError):
            deal_cards(create_deck(), "2", 5)


if __name__ == "__main__":
    unittest.main()
