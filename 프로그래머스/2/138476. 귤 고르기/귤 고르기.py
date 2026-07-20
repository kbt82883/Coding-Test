def solution(k, tangerine):
    # lst = tangerine.sort()
    dic = {}
    
    for x in tangerine:
        if x in dic:
            dic[x] += 1
        else:
            dic[x] = 1
        
    dic = dict(sorted(dic.items(), key=lambda x:x[1], reverse=True))
    
    total = 0
    ans = 0
    for key in dic:
        total += dic[key]
        ans += 1
        if total >= k:
            return ans
    