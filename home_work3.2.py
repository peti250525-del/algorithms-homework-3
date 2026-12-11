def max_piece_length(lengths: list[int], k: int) -> int:
    if not lengths or k <= 0:
        return 0

    low = 1
    high = max(lengths)
    ans = 0

    while low <= high:
        mid = low + (high - low) // 2
        pieces = 0
        for length in lengths:
            pieces += length // mid

        if pieces >= k:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1

    return ans


if __name__ == "__main__":
    lengths = [10, 15, 20]
    k = 100
    print(max_piece_length(lengths, k))