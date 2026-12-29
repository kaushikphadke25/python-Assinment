divisible=lambda no :(no%5==0) or (no%3==0)

def main():
    data=[1,2,3,4,5,6]
    print("input data:",data)
    
    
    
    Fdata=list(filter(divisible,data))
    
    print("data after filter:",Fdata)
    
if __name__=="__main__":
    main()