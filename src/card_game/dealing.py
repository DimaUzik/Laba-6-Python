"""Модуль для роздачі карт гравцям."""


def deal_cards(deck, players, cards_each):
    """
    Роздає кожному гравцю задану кількість карт.

    Args:
        deck: Список карт, з якого роздають.
        players: Кількість гравців (ціле число більше нуля).
        cards_each: Кількість карт на одного гравця (ціле число не менше нуля).

    Returns:
        Кортеж (руки, залишок): список рук гравців і колода, що залишилась.

    Raises:
        TypeError: Якщо players або cards_each не є цілими числами.
        ValueError: Якщо значення некоректні або карт у колоді не вистачає.
    """
    if not isinstance(players, int) or not isinstance(cards_each, int):
        raise TypeError("Кількість гравців і карт має бути цілим числом")
    if players < 1 or cards_each < 0:
        raise ValueError("Має бути хоча б один гравець, а карт не менше нуля")
    needed = players * cards_each
    if needed > len(deck):
        raise ValueError(f"Потрібно {needed} карт, а в колоді {len(deck)}")
    hands = [deck[i:needed:players] for i in range(players)]
    return hands, deck[needed:]
