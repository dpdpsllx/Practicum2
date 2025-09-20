total = int(input())
silver = 96
ratio = 16
silver_price = 48
gold = silver // ratio
gold_price = (total - silver * silver_price) // gold
print(int(gold_price))
