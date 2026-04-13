
cities=["lah","khr","isl","fsd","okara"]
heros=["thor","IRON","captian"]

def print_len(list):
    print(len(list))
    
def print_list(list):
    for item in list:
        print(item,end=" ")


def cal_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)



def convert(usd_val):
    pkr_val=usd_val*290
    print(usd_val,"USD=",pkr_val,"PKR")

def even_odd(num):
    if num%2==0:
        return "Even"
    else:
        return "ODD"
    
print(even_odd(345))
    



