"""Модуль для створення та перемішування колоди карт."""
import random

SUITS = ("♠", "♥", "♦", "♣")
RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")


def create_deck():
    """
    Створює стандартну колоду з 52 карт.

    Returns:
        Список рядків, наприклад "A♠" або "10♥".
    """
    return [f"{rank}{suit}" for suit in SUITS for rank in RANKS]


def shuffle_deck(deck, seed=None):
    """
    Перемішує колоду і повертає нову, початкова не змінюється.

    Args:
        deck: Список карт.
        seed: Необов'язкове число, щоб перемішування можна було повторити.

    Returns:
        Новий перемішаний список карт.

    Raises:
        TypeError: Якщо deck не є списком.
    """
    if not isinstance(deck, list):
        raise TypeError("Колода має бути списком")
    shuffled = deck.copy()
    random.Random(seed).shuffle(shuffled)
    return shuffled
