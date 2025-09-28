class solution:
    def greatestcommondivisor(self, n):
        self.n = n # store the list
        return self

    # Method to calculate GCD of two numbers
    def gcd(self, a, b):
        while b != 0:
            a, b = b, a % b
        return a

    # Method to calculate GCD of the entire list
    def gcd_list(self):
        result = self.n[0]
        for num in self.n[1:]:
            result = self.gcd(result, num)
        return result

sol = solution()
print(sol.greatestcommondivisor([6,12,8]).gcd_list())
print(sol.greatestcommondivisor([6]).gcd_list())