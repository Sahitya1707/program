#quick sort
def quickSort(array):
    if (len(array))<2:
        return array
    else:
        pivot = array[0]
        less = [i for i in array[1:] if i <=pivot]
        greater = [i for i in array[1:] if i>= pivot]
        return quickSort(less) + [pivot] + quickSort(greater)
print(quickSort([2,1,44,321,431,4513,1341,4321132,3,4]))