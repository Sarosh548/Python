"""
def cal_sum(n):
    if(n==0):
       return 0
    return cal_sum(n-1)+n
print(cal_sum(2))
"""

def print_element(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_element(list,idx+1)

num=[2,3,4,5,5,]
print_element(num)
