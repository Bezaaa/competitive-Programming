class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        """ 
        when is it gonna fail if both sides of a hamster is H 
        how to knoaw the minimum 
        when we reach an H we check their left and right if one of them is changed to filled then the hamster has already ate
        """
        count = 0
        hams = list(hamsters)

        for i in range(len(hams)):
            if hams[i] != 'H':
                continue

            # Check whether already fed
            if (i > 0 and hams[i-1] == 'B') or \
               (i < len(hams)-1 and hams[i+1] == 'B'):
                continue

            # Prefer placing a bucket on the right
            if i < len(hams)-1 and hams[i+1] == '.':
                hams[i+1] = 'B'
                count += 1

            # Otherwise, try the left
            elif i > 0 and hams[i-1] == '.':
                hams[i-1] = 'B'
                count += 1

            # No available position
            else:
                return -1

        return count