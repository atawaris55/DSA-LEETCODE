class Solution(object):
    def kthDistinct(self, arr, k):
        fre={}
        for i in range(len(arr)):
            fre[arr[i]]=fre.get(arr[i],0)+1
        res=[]
        for i in range(len(arr)):
            if fre[arr[i]]==1:
                res.append(arr[i])
        
        if len(res)>=k:
            return res[k-1]
        else:
            return ""