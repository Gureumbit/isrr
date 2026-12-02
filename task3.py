def find_max_subarray(nums: list[int]) -> tuple[int, int, int, list[int]]:
    """Находит непрерывный подмассив с максимальной суммой за один проход O(n).

    Возвращает кортеж: (максимальная сумма, индекс начала, индекс конца, сам подмассив).
    """
    if not nums:
        raise ValueError("Массив не должен быть пустым.")

    max_sum = nums[0]
    current_sum = nums[0]
    best_start = 0
    best_end = 0
    current_start = 0

    for i in range(1, len(nums)):
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            current_start = i
        else:
            current_sum += nums[i]

        if current_sum > max_sum:
            max_sum = current_sum
            best_start = current_start
            best_end = i

    return max_sum, best_start, best_end, nums[best_start : best_end + 1]


def main() -> None:
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_sum, start, end, subarray = find_max_subarray(nums)

    print(f"Исходный массив: {nums}")
    print(f"Максимальная сумма: {max_sum}")
    print(f"Подмассив: {subarray}")
    print(f"Индексы: с {start} по {end}")


if __name__ == "__main__":
    main()
