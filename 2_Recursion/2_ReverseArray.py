class Solution:
    def func(self, arr, left, right):
        if left >= right:
            return
        arr[left], arr[right] = arr[right], arr[left]
        self.func(arr, left + 1, right - 1)

    def reverseSubArray(self, arr, l, r):
        self.func(arr, l - 1, r - 1)
        return arr


# Main execution
if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    l = int(input("Enter left index (1-based): "))
    r = int(input("Enter right index (1-based): "))

    obj = Solution()
    result = obj.reverseSubArray(arr, l, r)

    print("Result:", result)