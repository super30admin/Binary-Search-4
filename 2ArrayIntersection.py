from collections import Counter

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:

        # Count how many times each number appears in the first array.
        count = Counter(nums1)

        result = []

        # Check each number in the second array.
        for num in nums2:

            # If the number is available, add it to the result.
            if count[num] > 0:
                result.append(num)

                # Reduce the count because we used this occurrence.
                count[num] -= 1

        return result


# Time Complexity: O(n + m), where n and m are the lengths
# of the two arrays. We visit each array once.
#
# Space Complexity: O(n) for storing the frequency map.from collections import Counter


#HASH MAP 

# class Solution:
#     def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:

#         # Count how many times each number appears in the first array.
#         count = Counter(nums1)

#         result = []

#         # Check each number in the second array.
#         for num in nums2:

#             # If the number is available, add it to the result.
#             if count[num] > 0:
#                 result.append(num)

#                 # Reduce the count because we used this occurrence.
#                 count[num] -= 1

#         return result


# Time Complexity: O(n + m), where n and m are the lengths
# of the two arrays. We visit each array once.
#
# Space Complexity: O(n) for storing the frequency map.