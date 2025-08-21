# write a recursive function to count the number of items in a list

def list_count(arr):
    
    
    if not arr:
        
        return 0
    else:
        count=1
        
        remaining_arr = arr[count:]
        return count + list_count(remaining_arr)

print(list_count([2,4,6]))

    
    
    
    