class Solution {
    public int[] shortestToChar(String s, char c) {
        int n= s.length();
        int[] left =new int[n];
        int[] right =new int[n];

        Arrays.fill(left,Integer.MAX_VALUE);
        Arrays.fill(right,Integer.MAX_VALUE);

        int run=Integer.MAX_VALUE;

        //eppo right array
        for(int i=0;i<n;i++){
            if(s.charAt(i)==c){
                run=0;
                right[i]=run;
            }else{
                if(run != Integer.MAX_VALUE){
                    run++;
                    right[i]=run;
                }
            }
        }

        //rigt array
        run= Integer.MAX_VALUE;
        for(int i=n-1;i>=0;i--){
             if(s.charAt(i)==c){
                run=0;
                left[i]=run;
            }else{
                if(run != Integer.MAX_VALUE){
                    run++;
                    left[i]=run;
                }
            }
        }
        int[]ans=new int[n];
        for(int i=0;i<n;i++){
            ans[i]=Math.min(right[i],left[i]);
        }
        return ans;

        }

    }
