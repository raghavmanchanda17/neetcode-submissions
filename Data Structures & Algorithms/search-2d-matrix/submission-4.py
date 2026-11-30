class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        j=0
        while j<len(matrix) and matrix[j][0]<=target:
            j+=1
        j-=1
        print(j)
        if j>=0:
            l=0
            r=len(matrix[0])-1
            while l<=r:
                mid=(l+r)//2
                if matrix[j][mid]==target:
                    return True
                elif matrix[j][mid]>target:
                    r=mid-1
                else:
                    l=mid+1
        return False
