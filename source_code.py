
def space(a):
    sp=''
    for i in range(0,a):
        sp=sp+" "
    return sp
def disk(a):
    dk=""
    try:
        for i in range(0,a):
            dk=dk+"* "
        dk+" "
        return dk
    except :
        return " "
def swap(src,des):

    if len(src)==0:
        print("enter the source with minimum 1 disk")
    else:
        top_disk=src.pop()
    if len(des)==0:
        des.append(top_disk)
    else:
        if (top_disk<des[-1]):
            des.append(top_disk)
        else:
            src.append(top_disk)

def disp(A,B,C):
    temp=5
    for i in range(-1,-6,-1):
        if(temp<=len(A)):
            print(space((12-2*A[temp-1])//2),disk(A[temp-1]),space((12-2*A[temp-1])//2),end="")
            
        else:
            
            print(space((12-2*0)//2),disk(0),space((12-2*0)//2),end="")

        if(temp<=len(B)):
            print(space((14-2*B[temp-1])//2),disk(B[temp-1]),space((14-2*B[temp-1])//2),end="")
        else:
            
            print(space((14-2*0)//2),disk(0),space((14-2*0)//2),end="")
        if(temp<=len(C)):
            print(space((12-2*C[temp-1])//2),disk(C[temp-1]),space((14-2*C[temp-1])//2),)
        else:
            
            print(space((12-2*0)//2),disk(0),space((12-2*0)//2),)
        temp-=1
       
def game(A,B,C):
    
    MOVES=0
    END=True
    while END:
        disp(A,B,C)
        print (space(5),"A",space(5),space(6),"B",space(5),space(6),"C",space(5))
        src=input("ENTER THE SOURCE OF THE DISK")
        des=input("ENTER THE DESTINATION OF THE DISK")
        
        if src == "A" and des == "B":
            swap(A,B)
        elif src == "B" and des == "A":
            swap(B,A)
        elif src == "A" and des == "C":
            swap (A,C)
        elif src == "C" and des == "A":
            swap (C,A)
        elif src == "B" and des == "C":
            swap (B,C)
        elif src == "C" and des == "B":
            swap (C,B) 
        elif src=="EXIT":
            END=False
        else:
            continue
        if len(C)==5:
            END=False
        MOVES+=1

    print("YOU HAVE FINALLY WON THIS GAME")
    with open("score.txt","a+") as file:
        K=str(MOVES)
        file.write(K+"\n")
    
def highscore():
    
        while True:
            with open("score.txt","r") as file:
                ls=file.readlines()
                for i in ls:
                    print(i)
            key=input("Press 1 for RESET and EXIT for EXIT")
            if key=="1":
                print ("Your Highscores will be permanently erased")
                with open("score.txt","w") as file:
                    file.write("")
            elif key=="EXIT":
                break


def main():

    A=[5,4,3,2,1]  
    B=[]
    C=[]
    while True:
        print('      MENU      ')
        print('*--------------*')
        print('      PLAY      ')
        print('   HIGHSCORE    ')
        print('      EXIT      ')
        print('Enter 1 for INFO')
        
        sel=input("Enter you choice in correct format")
        if sel=="PLAY":
            A=[5,4,3,2,1]  
            B=[]
            C=[]
            game(A,B,C)
        elif sel=="HIGHSCORE":
            highscore()
        elif sel=="EXIT":
            break
        elif sel=="1":
            with open('info.txt',"r") as file:
                buff=file.read()
                print(buff)
        else:
            print("Enter a valid input to play the game")

   

main()


