class solution:

    #reverse an array
    def solution_1(arr):
        left=0
        right=len(arr)-1
        while left<right:
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right-=1
        return "reverse",arr
    
    #find the maximum and minimum element
    def solution_2(arr):
        maximum=float("-inf")
        minimum=float('+inf')
        for i in range(len(arr)):
            if arr[i]<minimum:
                minimum=arr[i]
            elif arr[i]>maximum:
                maximum=arr[i]
        return "maximum and minimum in array-",maximum,"and",minimum
    
    #find the sum of elements
    def solution_3(arr):
        count=0
        for elements in arr:
            count+=elements
        return "sum of elements",count
    
    #find the second largest of elements
    def solution_4(arr):
        largest=float('-inf')
        s_largest=float('-inf')
        for i in range(0,len(arr)):
            if arr[i]>largest:
                s_largest=largest
                largest=arr[i]
        return "second largest",s_largest
    
    #count frequency of element
    def solution_5(arr,element):
        count=0
        for i in range(len(arr)):
            if arr[i]==element:
                count+=1
        return "frequency of elements",count
    
    #check if array is sorted
    def solution_6(arr):
        for i in range(1,len(arr)):
            if arr[i]<arr[i-1]:
                return "array is not sorted"
        return "array is sorted"
    
    #rotate array by k position
    def solution_7(nums,k):
        def reverse(nums,left,right):
            while left<right:
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
                right-=1
        reverse(nums,0,len(nums)-1)
        reverse(nums,0,k-1)
        reverse(nums,k,len(nums)-1)
        return "rotated array",nums
    
    #find pair with given sum
    def solution_8(nums,target):
        n=len(nums)
        hash_map={}
        for i in range(0,n):
            hash_map[nums[i]]=i
        for i in range(0,n):
            remain=target-nums[i]
            if remain in hash_map:
                if hash_map[remain]!=i:
                    return hash_map[remain],i
                
    #remove duplicate from array
    def solution_9(nums):
        if len(nums)==0:
            return 0
        i=0
        for j in range(1,len(nums)):
            if nums[i]!=nums[j]:
                nums[i+1]=nums[j]
                i+=1
        return nums
    
    #merge two sorted array
    def solution_10(nums1,nums2):
        i=0
        j=0
        merge=[]
        while i<len(nums1) and j<len(nums2):
            if nums1[i]<=nums2[j]:
                merge.append(nums1[i])
                i+=1
            else:
                merge.append(nums2[j])
                j+=1
        merge.extend(nums1[i:])
        merge.extend(nums2[j:])
        return merge
    
    #remove given element from array
    def solution_11(num,target):
        for i in range(0,len(num)-1):
            if num[i]==target:
                num.pop(i)
        return "after removing",num
    
    #missing in array
    def solution_12(num,n):
        expected_sum=n*(n+1)//2
        actual=sum(num)
        return "missing number is-",expected_sum-actual
    
    #find duplicates in array
    def solution_13(nums):
        s=set()
        duplicate=[]
        for num in nums:
            if num in s:
                duplicate.append(num)
            else:
                s.add(num)
        return duplicate
    
    #intersecton of two array
    def solution_14(num1,num2):
        freq={}
        result=[]
        for num in num1:
            freq[num]=freq.get(num,0)+1
        for num in num2:
            if num in freq and freq[num]>0:
                result.append(num)
                freq[num]-=1
        return result
    
    #union of two array
    def solution_15(num1,num2):
        return list(set(num1)|set(num2))
    
    #check array are equal 
    def solution_16(num1,num2):
        freq={}
        if len(num1)!=len(num2):
            return False
        for num in num1:
            freq[num]=freq.get(num,0)+1
        for num in num2:
            if num not in freq or freq[num]==0:
                return False
            freq[num]-=1
        return 
    
    #find leader element
    def solution_17(num):
        leader=[]
        maximum=float("-inf")
        for i in range(len(num)-1,-1,-1):
            if num[i]>maximum:
                maximum=num[i]
                leader.append(maximum)
        return leader
    
    #move zeroes to the end
    def solution_18(nums):
        if len(nums)==1:
            return
        i=0
        while i<len(nums):
            if nums[i]==0:
                break
            i+=1
        j=i+1
        while j<len(nums):
            if nums[j]!=0:
                nums[i],nums[j]=nums[j],nums[i]
                i+=1
            j+=1
        return nums
    
    #find subarray with given sum
    def solution_19(num,sum):
        start=0
        current_sum=0
        for i in range (len(num)):
            current_sum+=num[i]
            while current_sum>sum and start<=i:
                current_sum-=num[start]
                start+=1
            if current_sum==sum:
                return num[start:i+1]
    
    #rotate array by k position to left
    def solution_20(num,k):
        def reverse(num,start,end):


l=[1,2,0,0,89,7,9,0,6,54,2]
obj=solution.solution_19(l,105)
print(obj)



    




    



    