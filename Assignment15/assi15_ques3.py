checkodd=lambda no :(no%2==1)

def main():
    data=[1,2,3,4,5,6]
    print("input data:",data)
    
    
    
    Fdata=list(filter(checkodd,data))
    
    print("data after filter:",Fdata)
    
if __name__=="__main__":
    main()