class solution:
    def selection_sort(self, arr):
        n = len(arr)
        for i in range(0,n):
            min_ind = i
            for j in range(i+1, n):
                if arr[j] < arr[min_ind]:
                    min_ind = j
            arr[i] , arr[min_ind] = arr[min_ind], arr[i]
        return arr
    
if __name__ == "__main__":
    arr = [64,25,12,22,11]

    obj = solution()
    sorted_arr = obj.selection_sort(arr)

    print("Sorted array:", sorted_arr)