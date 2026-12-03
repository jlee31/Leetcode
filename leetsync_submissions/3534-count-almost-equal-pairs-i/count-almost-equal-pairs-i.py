class Solution:
    def countPairs(self, nums: List[int]) -> int:
        seen = {}
        total = 0
        max_len = max(len(str(num)) for num in nums)
        print(max_len)
        new = [0] * len(nums)
        for i in range(len(nums)):
            s = str(nums[i])
            zeros = max_len - len(s)
            s = "0" * zeros + s
            new[i] = s

        for s in new:
            variants = set()
            variants.add(s)
            digits = list(s)

            for i in range(len(digits)):
                for j in range(i + 1, len(digits)):
                    digits[i], digits[j] = digits[j], digits[i]
                    variants.add("".join(digits))
                    digits[i], digits[j] = digits[j], digits[i]

            for v in variants:
                total += seen.get(v, 0)

            seen[s] = seen.get(s, 0) + 1

        return total