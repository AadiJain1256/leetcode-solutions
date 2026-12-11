"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        new_node={}
        if not head:
            return None
        else:
            curr=head
            while curr:
                new_node[curr]=Node(curr.val)
                curr=curr.next
            curr=head
            while curr:
                new_node[curr].next=new_node.get(curr.next)
                new_node[curr].random=new_node.get(curr.random)
                curr=curr.next
        
        return new_node[head]
