def solution(n):
    answer = 0
    
    # 1 1
    # 2 2
    # 3 3
    # 4 5
    # 5 8
    # 6 13
    
    a = 1
    b = 2
    if n==1:
        return a
    if n == 2:
        return b
    
    lst = [a,b]
    for i in range(2,n):
        lst.append(lst[i-2]+lst[i-1])
    
    return lst[n-1] %1234567