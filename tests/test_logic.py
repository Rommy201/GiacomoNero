import unittest

from card_counter import CardCounter
from strategy import BlackjackStrategy
from validation import deck_count, positive_number


class ValidationTests(unittest.TestCase):
    def test_positive_amounts_accept_decimal_comma(self):
        self.assertEqual(positive_number(' 2,50 '), 2.5)
        for value in ('0', '-1', 'nan', 'inf', ''):
            with self.subTest(value=value), self.assertRaises(ValueError):
                positive_number(value)

    def test_decks_are_whole_and_between_one_and_eight(self):
        self.assertEqual(deck_count('1'), 1)
        self.assertEqual(deck_count('8.0'), 8)
        for value in ('0', '1.5', '9', 'nan'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                deck_count(value)


class CardCounterTests(unittest.TestCase):
    def test_selected_decks_determine_total_cards(self):
        counter = CardCounter()
        for decks in (1, 6, 8):
            counter.set_decks(decks)
            self.assertEqual(counter.get_cards_remaining(), decks * 52)

    def test_count_and_undo(self):
        counter = CardCounter()
        counter.set_decks(1)
        for card in ('2', '5', 'A', '9'):
            counter.add_card(card)
        self.assertEqual(counter.get_running_count(), 1)
        self.assertEqual(counter.get_cards_remaining(), 48)
        counter.remove_card('A')
        self.assertEqual(counter.get_running_count(), 2)
        self.assertEqual(counter.get_cards_remaining(), 49)

    def test_bankroll_results_and_statistics(self):
        counter = CardCounter()
        counter.set_bankroll(100)
        counter.record_hand_result('win', 10)
        counter.record_hand_result('blackjack', 10)
        counter.record_hand_result('loss', 5)
        counter.record_hand_result('push', 5)
        self.assertEqual(counter.current_bankroll, 120)
        self.assertEqual(counter.hands_played, 4)
        self.assertEqual(counter.hands_won, 2)
        self.assertEqual(counter.hands_lost, 1)
        self.assertEqual(counter.hands_pushed, 1)


class StrategyTests(unittest.TestCase):
    def setUp(self):
        self.strategy = BlackjackStrategy()

    def test_pair_of_aces_is_split_against_every_upcard(self):
        for dealer in ('2', '3', '4', '5', '6', '7', '8', '9', '10', 'A'):
            with self.subTest(dealer=dealer):
                result = self.strategy.get_suggestion(12, dealer, is_soft=True, is_pair=True)
                self.assertEqual(result['action'], 'SPLIT')

    def test_soft_18_and_19_stand_if_double_is_unavailable(self):
        for total in (18, 19):
            with self.subTest(total=total):
                double = self.strategy.get_suggestion(total, '6', is_soft=True, num_cards=2)
                self.assertEqual(double['action'], 'DOUBLE')
                self.assertIn('stai', double['description'])
                no_double = self.strategy.get_suggestion(total, '6', is_soft=True, num_cards=3)
                self.assertEqual(no_double['action'], 'STAND')

    def test_hard_double_falls_back_to_hit(self):
        result = self.strategy.get_suggestion(10, '6', num_cards=3)
        self.assertEqual(result['action'], 'HIT')


if __name__ == '__main__':
    unittest.main()