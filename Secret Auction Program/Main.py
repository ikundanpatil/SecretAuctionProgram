from art import logo

print(logo)

def highest_bidder(bidding_dic):
    winner = ""
    highest_bid = 0

    for bidder in bidding_dic:
        bid_amt = bidding_dic[bidder]
        if bid_amt > highest_bid:
            highest_bid = bid_amt
            winner = bidder


    print(f"The winner is {winner} with a bid of ${highest_bid}")

bids = {}

continue_bidding = True

while continue_bidding:
    name = input("What Is Your Name?: ")
    price = int(input("What's Your Bid?: $"))
    bids[name] = price
    should_continue = input("Are There Any Other Bidders? Type 'yes' or 'no'. \n")
    if should_continue == "yes":
        print("\n" * 100)
        continue
    else:
        continue_bidding = False
        highest_bidder(bids)