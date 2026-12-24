class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        1. count all elems using hash map
        2. map each freq to num
        3. iterate from end (biggest freq) for k elems  
        '''

        num_map = defaultdict(int)
        freq_map = defaultdict(list)
        for i in nums:
            num_map[i] += 1
        
        for num, freq in num_map.items():
            freq_map[freq].append(num)
        
        ans = []
        for i in range(len(nums), 0, -1):
            for num in freq_map[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans

        