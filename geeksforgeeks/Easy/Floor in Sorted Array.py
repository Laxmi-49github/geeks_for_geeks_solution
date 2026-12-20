class Solution:
    def findFloor(self, arr: list[int], x: int) -> int:
        # code here
        low=0
        high=len(arr)-1
        ans=-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]<=x:
                ans=mid
                low=mid+1
            else:
                high=mid-1
        return ans
