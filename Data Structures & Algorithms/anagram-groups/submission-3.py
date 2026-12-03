class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen=defaultdict(list)
        #stores like {"a": [10, 20],"b": [50, 60]}
        for s in strs:
            count=[0]*26
            #count is an array of size 36, count=[0,0,0..]
            for character in s:
                #like a in act-
                count[ord(character)-ord("a")]+=1
                #count[a-a] which is count[0]=1
                #count [c-a] which is count[2]=1
                #count of [t-a] which is count[]=1
                #now similarly for cat also same things
            res=tuple(count)
            #now its a tuple res=(0,1,0..)
            seen[res].append(s)
            #seen= {(1, 0, 1, ...): ["act", "cat"]}
        return list(seen.values())

