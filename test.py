
def main():
    global raw_data
    raw_data=[]
    new_number()
    order()
    mean()
    mode()
    
def new_number():
    global count
    count = int(input('enter the number of items in the list: '))
    
    for _ in range(count):
        numbers = int(  input('enter the numbers you want to arrange: ' ))
        raw_data.append(numbers)
        print(raw_data)
        
def order():
    global list_order
    print('you can choose a way to arrange your list\n Either ascending or descending order ')
    list_order = input('how do you want to order your list?\n type a for ascending or d for descending: ').lower().strip()
    if list_order == 'd' or list_order == 'descending':
        raw_data.sort()
        raw_data.reverse()
        print(raw_data)
    elif list_order == 'a' or list_order =='ascending':
        raw_data.sort()
        print(raw_data)
    else:
        print('invalid choice')
        
def mean():
    global total
    total = sum(raw_data)
    average = total/count
    
    print('mean = ', average)



    
def mode():
    counts = {}   # step 1: store frequencies

    # step 2: count occurrences
    for num in raw_data:
        if num in counts:
            # increase count
            counts[num] += 1
        else:
            # initialize count
            counts[num] = 1

    # step 3: find highest frequency
    max_count = 0
    for value in counts.values():
        # update max_count
        if value > max_count:
            max_count = value
        else:
            pass

    # step 4: collect all modes
    modes = []
    for key, value in counts.items():
        if value == max_count:
            # add to modes
            modes.append(key)

    # step 5: handle result
    if max_count == 1:
        print("no mode")
    else:
        print("mode(s):", modes, "appearing", max_count, "times")
    
    
main()