class Solution {
    public int search(int[] nums, int target) {
        int l=0;
        int r=nums.length-1;
        while (l<=r){
            int i=l+(r-l)/2;
            if (target<nums[i]){
                r=i-1;
            } else if (target>nums[i]){
                l=i+1;
            } else {
                return i;
            } 
        }
        return -1;
    }
}
