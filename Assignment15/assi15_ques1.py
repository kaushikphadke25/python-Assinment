square= lambda no: no+5
increment= lambda no:no+1
    
def main():
    data=[1,2,3,4,5,6]
    print("input data:",data)
    
    Fdata=list(map(square,data))
    print("data after filter:",Fdata)
    
    
    mdata=list(map(increment,Fdata))
    print("data after map:",mdata)
    
if __name__=="__main__":
    main()