class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        writeptr = m + n - 1
        nums1currptr = m - 1
        nums2currptr = n - 1

        while nums2currptr >= 0:

            # compare nums1ptr and nums2ptr,
            # whichever is greater write to writeptr

            if nums1currptr < 0 or nums2[nums2currptr] > nums1[nums1currptr]:
                # write nums 2
                nums1[writeptr] = nums2[nums2currptr]
                nums2currptr -= 1
            else:
                # write nums 1
                nums1[writeptr] = nums1[nums1currptr]
                nums1currptr -= 1
            
            writeptr -= 1
        