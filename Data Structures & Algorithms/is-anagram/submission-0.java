class Solution {
    public boolean isAnagram(String s, String t) {
        String[] a = s.split("");
        String[] b = t.split("");
        Arrays.sort(a);
        Arrays.sort(b);

        if(Arrays.compare(a, b) == 0){
            return true; 
        }
        return false;
    }
}
