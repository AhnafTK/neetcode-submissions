class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        l, r = 0, len(s1)

        mp = {}
        for val in s1:
            if val in mp:
                mp[val] += 1
            else:
                mp[val] = 1

        while r <= len(s2):
            window_mp = {}
            for i in range(l, r):
                if s2[i] in window_mp:
                    window_mp[s2[i]] += 1
                else:
                    window_mp[s2[i]] = 1
            print(window_mp)
            if window_mp == mp:
                return True
            window_mp = {}
            print("-")
            l += 1
            r += 1
        return False
