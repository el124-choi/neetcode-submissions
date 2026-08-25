class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashMap<Integer, Integer> numbers = new HashMap<Integer, Integer>(); 
        
        for(int i = 0; i < (nums.length); i++){
            numbers.put(nums[i], 0);
        };
        if(numbers.size() != (nums.length)){
            return true; 
        };
        return false; 
    }
}