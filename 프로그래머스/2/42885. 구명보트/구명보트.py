def solution(people, limit):
    lst = sorted(people)
    
    l = 0
    r = len(lst)-1
    
    ans = 0
    while l<r:
        if lst[r] + lst[l] > limit:
            r-=1
            ans+=1
        else:
            l+=1
            r-=1
            ans+=1
    if l==r:
        ans+=1
    return ans
        
        