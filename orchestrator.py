from fsrs import Scheduler, Card, Rating, ReviewLog
from cards import VocabularyCard
from agent import Agent
from datetime import datetime, timezone


class Challenges:
    def __init__(self):
        self.agent = Agent()
        self.challenges = []
        self.cards = []

        self.scheduler = Scheduler()

    def new_card(self):
        # response = self.agent.agent.invoke(
        #     {
        #         "messages": [
        #             {
        #                 "role": "user",
        #                 "content": "Generate one vocabulary card",
        #             }
        #         ]
        #     },
        # )

        card = Card()

        # self.challenges.append(response["structured_response"])
        self.cards.append(card)

    def list_cards(self):
        return self.cards

    def due(self):
        return [card for card in self.cards if card.due <= datetime.now(timezone.utc)]

    def to_learn(self):
        pass

    def review(self):
        for i, card in enumerate(self.due()):
            int_rating = int(input("rating 1-4"))
            if int_rating == 1:
                rating = Rating.Again
            if int_rating == 2:
                rating = Rating.Hard
            if int_rating == 3:
                rating = Rating.Good
            if int_rating == 4:
                rating = Rating.Easy

            new_card, review_log = self.scheduler.review_card(card, rating)
            self.cards[i] = new_card

    def learn(self):
        pass
