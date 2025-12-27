import time

# 1 Жадібний алгоритм
def find_coins_greedy(amount, coins=[50, 25, 10, 5, 2, 1]):
    coins_used = {}
    remaining = amount
    for coin in sorted(coins, reverse=True):
        count = remaining // coin
        if count > 0:
            coins_used[coin] = count
            remaining -= coin * count
    return coins_used

# 2 Динамічне програмування
def find_min_coins(amount, coins=[50, 25, 10, 5, 2, 1]):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    last_coin = [-1] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0 and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin
    
    coins_used = {}
    current = amount
    while current > 0:
        coin = last_coin[current]
        if coin in coins_used:
            coins_used[coin] += 1
        else:
            coins_used[coin] = 1
        current -= coin
    
    return coins_used

# 3 Приклади та порівняння часу виконання
amount = 113

# Жадібний
start = time.time()
greedy_result = find_coins_greedy(amount)
end = time.time()
print("Greedy:", greedy_result, "| Час:", end - start)

# Динамічне програмування
start = time.time()
dp_result = find_min_coins(amount)
end = time.time()
print("Dynamic Programming:", dp_result, "| Час:", end - start)