class Solution:
    def countFreq(self, arr, target):
        # code here
        def lowerBound():
            low=0
            high=len(arr)-1
            ans=len(arr)
            while low<=high:
                mid=(low+high)//2
                if arr[mid]>=target:
                    ans=mid
                    high=mid-1
                else:
                    low=mid+1
            return ans
        
        def upperBound():
            low=0
            high=len(arr)-1
            ans=len(arr)
            while low<=high:
                mid=(low+high)//2
                if arr[mid]>target:
                    ans=mid
                    high=mid-1
                else:
                    low=mid+1
            return ans
        
        return upperBound()-lowerBound()
            