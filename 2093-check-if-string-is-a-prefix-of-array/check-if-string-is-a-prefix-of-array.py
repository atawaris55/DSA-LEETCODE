class Solution(object):
    def isPrefixString(self, s, words):
        st=''
        for i in range(len(words)):
            st+=words[i]
            if s==st:
                return True
        return False