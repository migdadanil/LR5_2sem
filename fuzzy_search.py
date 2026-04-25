def levenshtein(s1, s2):
    s1 = s1.lower()
    s2 = s2.lower()

    rows = len(s1) + 1
    cols = len(s2) + 1
    table = []

    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(0)
        table.append(row)

    for i in range(rows):
        table[i][0] = i
    for j in range(cols):
        table[0][j] = j

    for i in range(1, rows):
        for j in range(1, cols):
            if s1[i - 1] == s2[j - 1]:
                table[i][j] = table[i - 1][j - 1]
            else:
                delete = table[i - 1][j] + 1
                insert = table[i][j - 1] + 1
                replace = table[i - 1][j - 1] + 1
                table[i][j] = min(delete, insert, replace)

    return table[rows - 1][cols - 1]


def fuzzy_search(orders_dict, user_list, threshold):
    exact = []
    appox = []

    for user_item in user_list:
        if user_item in orders_dict:
            exact.append(user_item)
        else:
            min_distance = float("inf")
            best_match = None

            for key in orders_dict:
                distance = levenshtein(user_item, key)
                if distance < min_distance:
                    min_distance = distance
                    best_match = key

            if min_distance <= threshold:
                appox.append((user_item, best_match))

    return exact, appox


# тестовые данные
orders_dict = {
    "apple": 100,
    "banana": 50,
    "cherry": 30,
    "grape": 80,
    "mango": 60,
}

user_list = ["apple", "banan", "chery", "grpe", "xyz", "mango"]
threshold = 2

exact, appox = fuzzy_search(orders_dict, user_list, threshold)

print("Точные совпадения:", exact)
print("Похожие совпадения:", appox)
