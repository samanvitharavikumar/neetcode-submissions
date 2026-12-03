class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        #["Hello","World"]
        for s in strs: 
            #consider Hello
            res+=str(len(s)) +"#"+s
            #len(s)=5,conv to str= "5#Hello"
            #res="5#Hello"
            #in iter two res= "5#Hello5#World"
        return res  
    
    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        
        while i<len(s):
            j=i #j=i=0 which is 5
            while s[j]!="#": 
                #s[j] is not hash so move fwd
                j=j+1 #j=1
            length=int(s[i:j]) 
            #store the length so length=s[0:j]
            #j=1 so length=int(5)=5
            res.append(s[j+1:j+1+length])
            #s[2:7] which is hello.
            #res=[hello]
            i=j+1+length #i=1+1+5=7. re start frmo index 7 
        return res
