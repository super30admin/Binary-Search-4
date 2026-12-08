class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        # Always perform binary search on the smaller array.
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        left = 0
        right = m

        # Find a partition where the left and right sides are correctly divided.
        while left <= right:

            i = (left + right) // 2
            j = (m + n + 1) // 2 - i

            # Get the elements around the partition.
            left1 = float('-inf') if i == 0 else nums1[i - 1]
            right1 = float('inf') if i == m else nums1[i]

            left2 = float('-inf') if j == 0 else nums2[j - 1]
            right2 = float('inf') if j == n else nums2[j]

            # Check if both partitions are correct.
            if left1 <= right2 and left2 <= right1:

                # For odd total length, the left side contains the median.
                if (m + n) % 2 == 1:
                    return max(left1, left2)

                # For even total length, average the two middle elements.
                return (max(left1, left2) + min(right1, right2)) / 2

            # Too many elements from nums1 are on the left.
            elif left1 > right2:
                right = i - 1

            # We need more elements from nums1 on the left.
            else:
                left = i + 1


# Time Complexity: O(log(min(m, n))) because we use binary
# search on the smaller array.
#
# Space Complexity: O(1) because we only use a few variables.