def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin
            
    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    # coins = [1, 2, 5, 10, 25, 50]
    # Створюємо таблицю для зберігання мінімальної кількості монет для кожної суми
    # Ініціалізуємо нескінченністю, крім 0
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    
    # Таблиця для відстеження останньої доданої монети (для реконструкції результату)
    coin_used = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                if min_coins[i - coin] + 1 < min_coins[i]:
                    min_coins[i] = min_coins[i - coin] + 1
                    coin_used[i] = coin
    
    # Реконструкція результату у вигляді словника
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
        
    return dict(sorted(result.items(), reverse=True))


amount = 113
print(f"Жадібний алгоритм для {amount}: {find_coins_greedy(amount)}")
print(f"Динамічне програмування для {amount}: {find_min_coins(amount)}")