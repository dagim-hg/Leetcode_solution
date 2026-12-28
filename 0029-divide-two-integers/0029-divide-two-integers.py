
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # Determine the sign of the result
        negative = (dividend < 0) != (divisor < 0)

        # Work with positive numbers
        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        # Subtract the largest possible multiples of divisor
        while dividend >= divisor:
            temp = divisor
            multiple = 1

            # Double divisor using bit shifting
            while dividend >= (temp << 1):
                temp <<= 1
                multiple <<= 1

            dividend -= temp
            quotient += multiple

        # Apply the sign
        if negative:
            quotient = -quotient

        # Handle 32-bit integer overflow
        return min(max(quotient, INT_MIN), INT_MAX)
