import random, time, threading


#Used to make a random lsit of numbers
def makeList(length, maxRange):
    numList = []

    for i in range(length):
        number = random.randint(0,maxRange)
        numList.append(number)

        
    print(f"{length} long list with a range of {maxRange}")
    print("the list is",numList)
    #print("the sorted list is",sorted(numList))
    print()
    
    return numList



#Bubble sort
def bubbleSort(numList):
    start = time.time()
    length = len(numList)
    skip = 0
    
    while skip != length-1:
        skip = 0
        for i in range(length-1):
            j = i + 1
            if length > j:
                if numList[i] > numList[j]:
                    temp = numList[j]
                    numList[j] = numList[i]
                    numList[i] = temp
                else:
                    skip += 1
                    
    end = time.time()
    print("Bubble sort took",round(end-start,3), "seconds")
    print()



#Sleep sort
def sleepSort(numList):
    start = time.time()
    newList = []
    threads = []
    length = len(numList)
    smallest = numList[0]
    largest = numList[0]
    
    for i in range(length):
        if numList[i] < smallest:
            smallest = numList[i]
        if numList[i] > largest:
            largest = numList[i]
    listRange = largest - smallest
    increment = listRange/length
    print("range is",listRange)
    print(increment,"increments")

    def sleeper(num, delay):
        #print(f"thread{num} sleeps for {delay}\n")
        time.sleep(delay)
        newList.append(num)
        #print(f"thread{num} wakes\n")
        
        
    if increment < 1:
        for i in numList:
            delay = (i * increment)/1
            t = threading.Thread(target=sleeper, args=(i, delay))
            threads.append(t)
            t.start()
    else:
        for i in numList:
            delay = i / 1
            t = threading.Thread(target=sleeper, args=(i, delay))
            threads.append(t)
            t.start()
            
    for t in threads:
            t.join()
            

    end = time.time()
    print("Sleep sort took",round(end-start,3), "seconds")
    print(newList)
    print()



#Quick sort
# def quickSort(numList):
#     start = time.time()
#     length = len(numList)
#     print(numList)
#     median = length // 2
#     print("pivot is",numList[median])
#     i = 0
#     j = length - 1
#     print("i is",numList[i])
#     print("j is",numList[j])
#     if numList[i] > numList[median]:
        
    
    
    

numList = makeList(5,10)    #creates the list (length,range)
storedList = numList
bubbleSort(numList)     #Average sort
numList = storedList
sleepSort(numList)      #Good with small ranges
numList = storedList
#quickSort(numList)      #

