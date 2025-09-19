def solution(n, bans):
    def string_to_order(s):
        # Convert string to global position
        length = len(s)
        order = 0

        # Add count of all shorter strings
        for i in range(1, length):
            order += 26 ** i

        # Add lexicographic position within same length
        for i, c in enumerate(s):
            pos = ord(c) - ord('a')
            order += pos * (26 ** (length - 1 - i))

        return order + 1  # 1-indexed

    def order_to_string(order):
        # Convert position to string
        if order <= 0:
            return ""

        # Find string length
        length = 1
        total = 0
        while total + 26**length < order:
            total += 26**length
            length += 1

        # Position within same length
        pos_in_length = order - total - 1

        # Build string
        result = ""
        for i in range(length):
            pos_in_length, remainder = divmod(pos_in_length, 26)
            result = chr(ord('a') + remainder) + result

        return result

    # Calculate banned spell positions
    ban_orders = [string_to_order(ban) for ban in bans]
    ban_orders.sort()

    # Find nth spell after deletions
    current_n = n
    for ban_order in ban_orders:
        if ban_order <= current_n:
            current_n += 1
        else:
            break

    return order_to_string(current_n)