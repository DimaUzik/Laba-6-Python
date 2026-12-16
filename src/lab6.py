"""
Основна програма для Лабораторної роботи № 6.

Використовує власний пакет card_game, модуль math зі стандартної
бібліотеки та сторонній пакет requests.
"""
import math

import requests

from card_game.deck import create_deck, shuffle_deck
from card_game.dealing import deal_cards


def main():
    """Демонструє роботу пакета card_game."""
    deck = create_deck()
    print(f"Створено колоду, карт: {len(deck)}")
    print(f"Перші 5 карт: {deck[:5]}")

    shuffled = shuffle_deck(deck, seed=42)
    print(f"Після перемішування: {shuffled[:5]}")

    hands, rest = deal_cards(shuffled, players=4, cards_each=5)
    for number, hand in enumerate(hands, 1):
        print(f"Гравець {number}: {', '.join(hand)}")
    print(f"У колоді залишилось: {len(rest)}")

    try:
        deal_cards(rest, players=10, cards_each=5)
    except ValueError as error:
        print(f"Помилка роздачі: {error}")

    print(f"Квадратний корінь з кількості карт у колоді: {math.sqrt(len(rest)):.2f}")

    try:
        response = requests.get("https://api.github.com", timeout=10)
        response.raise_for_status()
        print(f"Запит до GitHub API успішний, статус {response.status_code}")
    except requests.exceptions.RequestException as error:
        print(f"Не вдалося підключитися до GitHub API: {error}")


if __name__ == "__main__":
    main()
