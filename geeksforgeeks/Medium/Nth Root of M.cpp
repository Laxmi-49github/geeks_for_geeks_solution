class Solution:
    def nthRoot(self, n, m):
       # code here
       low=0
       high=m
       while low<=high:
           mid=(low+high)//2
           power=1
           for i in range(n):
               power*=mid
           if power==m:
               return mid
           elif power<m:
               low=mid+1
           else:
               high=mid-1
       return -1
