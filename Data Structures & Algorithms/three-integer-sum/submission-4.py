class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #brute forve we check ever possible triplet and if theres a match add to the array
        #toptimal if we sprt the array we can use the two pointer technique by finding two indices that add to 0. if the sum is bigger than 0 move the right pinter. if the sum is less than 0 we need to make the sum bigger so we move left pointer.
        #To ensure no duplicates once we find a match we move the left pointer to see if we find any more matches, and check the value wasnt the same as the previous. using a while loop and until l < r. since it is sorted if we finda valid i,j,k triplet, i is already fixed if we find a valif j and k we make sure moving the left pointer is different values. O(N^2) time.

        ans = []
        
        nums.sort()
        for i in range(len(nums)):
            #skip duplcate pair
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums)-1
            
            

            while left < right:
                target = nums[i] + nums[left] + nums[right]
                if target < 0:
                    left+=1
                elif target > 0:
                    right-=1
                else:
                    ans.append([nums[i],nums[left],nums[right]])
                    left+=1
                    while nums[left] == nums[left-1] and left < right:
                        left+=1
        
        return ans




        
        
        