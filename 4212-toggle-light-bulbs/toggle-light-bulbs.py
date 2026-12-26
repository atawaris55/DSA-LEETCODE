class Solution(object):
    def toggleLightBulbs(self, bulbs):
        dici={}
        for i in range(len(bulbs)):
            if bulbs[i] not in dici:
                dici[bulbs[i]]=1
            else:
                dici[bulbs[i]]=1-dici[bulbs[i]]
        liss=[]
        
        for key in dici:
            if dici[key]==1:
                liss.append(key)
        liss.sort()
        return liss
        

        