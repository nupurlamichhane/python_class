import random

random.seed(42)

friends = ["Ramesh", "Sunita", "Bikash", "Anjali", "Dipak"]
total_bill = 3750


def split_bill(friends, total):
    share = total / len(friends)
    return share


def pick_lucky(friends):
    lucky_person = random.choice(friends)
    return lucky_person


def final_summary(friends, total):
    share = split_bill(friends, total)
    lucky_person = pick_lucky(friends)

    print("---- Bill Split ----")
    for friend in friends:
        print(f"{friend} pays: NPR {share:.2f}")

    print(f"\nLucky person: {lucky_person} (pays an extra NPR 50 lucky tax)")

    lucky_total = share + 50   # local variable, only used for the lucky person's total
    print(f"{lucky_person}'s total payment: NPR {lucky_total:.2f}")

final_summary(friends, total_bill)