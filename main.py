from orchestrator import Challenges


def main():
    challenges = Challenges()
    for _ in range(2):
        challenges.new_card()
    print(challenges.list_cards())
    while True:
        print("")
        print(challenges.due())

        if challenges.due() != []:
            challenges.review()
        else:
            exit(0)

        print(challenges.list_cards())


if __name__ == "__main__":
    main()
