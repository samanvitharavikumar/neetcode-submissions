
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #10-20-30-null
        prev = None #store prev pointer
        curr = head #curr is 10

        while curr: #valid as curr is 10
            next_node = curr.next #next mode is saved and is 20
            curr.next = prev #but curr.next is assigned to prev to reverse so 10.next is none.
            prev = curr #move prev . it is assigned to 10.
            curr = next_node #now curr is moved to 20 and its repeated
    #like a sliding window 
        return prev
