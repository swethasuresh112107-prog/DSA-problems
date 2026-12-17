class Solution(object):
    def topKFrequent(self, nums, k):
        freq={}
        result=[]
        count=0
        for i in nums:
            freq[i]=freq.get(i,0)+1
        
        a= sorted(freq, key=lambda x: freq[x], reverse=True)
        for key in a:
           if len(result)<k:
             result.append(key)
            
        return result
        