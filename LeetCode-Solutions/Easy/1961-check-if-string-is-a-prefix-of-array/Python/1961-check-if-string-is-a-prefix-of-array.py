class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        sol=""
        j=0
        for i in range(len(words)):
            if words[i] in s[j:j+len(words[i])]:
                sol+=words[i]
                j+=len(words[i])
            else:
                break
        if s == sol[0:len(s)]:
            return True
        else:
            return False