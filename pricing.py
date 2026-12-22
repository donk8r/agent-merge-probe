def discounted(price, percent):
    return price * (100 - percent) / 100


def total(prices):
    return sum(prices)


def average(prices):
    return total(prices) / len(prices)


def unreviewed():
    return "pushed after the approval"
