def tower_of_honoi(S:str,H:str,D:str,N:int):

    if N==0:
        return


    tower_of_honoi(S,D,H,N-1)
    print(f"{S}->{D}")
    tower_of_honoi(H,S,D,N-1)
   

if __name__=="__main__":
    n=3

    print(f"{n}\t0\t0")
    print("A\tB\tC")

    tower_of_honoi("A","B","c",n)

    print(f"0\t0\t{n}")
    print("A\tB\tC")