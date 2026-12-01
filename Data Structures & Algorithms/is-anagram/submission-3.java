class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> hmaps = new HashMap<>();
        HashMap<Character, Integer> hmapt = new HashMap<>();
        Integer n=s.length();
        if(n!=t.length()){
            return false;
        }
        for(int i =0; i<n; i++){
            if(hmaps.containsKey(s.charAt(i))){
                hmaps.put(s.charAt(i),hmaps.get(s.charAt(i))+1);
            }else{
                hmaps.put(s.charAt(i),1);
            }
            if(hmapt.containsKey(t.charAt(i))){
                hmapt.put(t.charAt(i),hmapt.get(t.charAt(i))+1);
            }else{
                hmapt.put(t.charAt(i),1);
            }
        }
        
        return(hmaps.equals(hmapt));
    }
}
