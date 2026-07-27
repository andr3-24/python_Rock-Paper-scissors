import random
import time
 

h, l = 15,15 #height, length
elements = [5,5,5] ## starting number of rock, paper, scissors

def printEnvironment(env):
    for i in range (0, h, 1):
        print()
        for j in range (0, l, 1):
            if (env[i][j] == 1 or env[i][j] == 0):
                print(" ", " ", end="")
            elif (env[i][j] == "r"):
                print("🪨", " ", end="")
            elif (env[i][j] == "p"):
                print("📄", " ", end="")
            elif (env[i][j] == "s"):
                print("🔪", " ", end="")
            else:
                print(env[i][j], " ", end="")
    print()
    print("------------------------------------------------------------", end="")
    

def initializeEnvironment():
    environment = [[1 for _ in range(h)] for _ in range(l)] #free space (1)
    
    for i in range (0, h, 1):
        for j in range (0, l, 1):
            if (i==0 or i == h-1 or j == 0 or j==l-1): #adding borders (0)
                environment[i][j] = 0
                
    #initialize elements        
    for i in range (0,3,1): 
        for j in range(0, elements[i], 1):
            while (True):
                rRow = random.randint(1,h-1)
                rCol = random.randint(1,l-1)
                    
                if (environment[rRow][rCol] != 1): #if the random coords coresponds to a non - free space position on the game map
                    continue 
                else:
                    break
            if (i==0):
                environment[rRow][rCol] = "r"
            elif (i==1):
                environment[rRow][rCol] = "p"
            else:
                environment[rRow][rCol] = "s"
    return environment

def getNeighbours(i, j, env):
    neighbours = [0 for x in range(8)]
    
    #neighbours array contains the neighbours of current element
    #up, down, left, right
    neighbours[0] = env[i-1][j]  #up
    neighbours[1] = env[i+1][j]  #down
    neighbours[2] = env[i][j-1]  #left
    neighbours[3] = env[i][j+1]  #right
    
    # diagnal
    neighbours[4] = env[i-1][j-1]  # up left
    neighbours[5] = env[i-1][j+1]  # up right
    neighbours[6] = env[i+1][j-1]  # down left
    neighbours[7] = env[i+1][j+1]  # down right
    
    return neighbours

def printWinner(obj):
    print()
    if (obj == "r"):
        print("Rock Wins!")
    elif (obj == "p"):
        print("Paper Wins!")
    else:
        print("Scissors Wins!")
    print()

def checkStop(env):
    allElements = []
    for i in range (1, h-1, 1):      #double for loop scans every possible position in 
        for j in range (1, l-1, 1):  #the free space and it's searching only inside the given borders
            if (env[i][j] == 1):
                continue
            else:
                allElements.append(env[i][j])
                
    if (len(set(allElements)) == 1): #if all same
        printWinner(allElements[0])
        return True
    return False


def RandomValidMove(i, j, env, validMoves):
    #perform random move because all neighbours in neighbor epty space values
    
    current = env[i][j]
    moveValue = validMoves[random.randint(0,len(validMoves)-1)]
    
    if (moveValue == 0):   #up
        env[i-1][j] = current
    elif(moveValue == 1):  #down
        env[i+1][j] = current
    elif(moveValue == 2):  #left 
        env[i][j-1] = current
    elif(moveValue == 3):  #right 
        env[i][j+1] = current
    elif(moveValue == 4):  #up left 
        env[i-1][j-1] = current
    elif(moveValue == 5):  #up right 
        env[i-1][j+1] = current
    elif(moveValue == 6):  #down left 
        env[i+1][j-1] = current
    else:                  #down right
        env[i+1][j+1] = current
    env[i][j] = 1
    
def printMap(table):
    print()
    col_widths = [max(len(str(item)) for item in col) for col in zip(*table)]
    
    for row in table:
        print(" | ".join(f"{str(item).ljust(width)}" for item, width in zip(row, col_widths)))
        
    print("-----------------------------", end="")
    print()
    
def play(i, j, env, validMoves):
    p = "p"
    r = "r"
    s = "s"
    current = env[i][j]
    moveValue = validMoves[random.randint(0,len(validMoves)-1)]
    
    if (current == "r"): #current is rock
    
        #if statements -> oponent = paper
        #else statements -> oponent = scissors
        
        if (moveValue == 0):   #up
            if (env[i-1][j] == p): 
                #paper wins
                env[i][j] = p
            else:
                #rock wins
                env[i-1][j] = r
        elif(moveValue == 1):  #down
            if (env[i+1][j] == p): 
                #paper wins
                env[i][j] = p
            else:
                #rock wins
                env[i+1][j] = r
        elif(moveValue == 2):  #left
            if (env[i][j-1] == p): 
                #paper wins
                env[i][j] = p
            else: 
                #rock wins
                env[i][j-1] = r
        elif(moveValue == 3):  #right 
            if (env[i][j+1] == p): 
                #paper wins
                env[i][j] = p
            else: 
                #rock wins
                env[i][j+1] = r
        elif(moveValue == 4):  #up left 
            if (env[i-1][j-1] == p): 
                #paper wins
                env[i][j] = p
            else: 
                #rock wins
                env[i-1][j-1] = r
        elif(moveValue == 5):  #up right 
            if (env[i-1][j+1] == p): 
                #paper wins
                env[i][j] = p
            else:
                #rock wins
                env[i-1][j+1] = r
        elif(moveValue == 6):  #down left 
            if (env[i+1][j-1] == p): 
                #paper wins
                env[i][j] = p

            else: 
                #rock wins
                env[i+1][j-1] = r            
        else:                  #down right
            if (env[i+1][j+1] == p):
                #paper wins
                env[i][j] = p
            else: 
                #rock wins
                env[i+1][j+1] = r
        
    elif (current == "p"): #current is paper
    
        #if statements -> oponent = scissors
        #else statements -> oponent = rock
        
        if (moveValue == 0):   #up
            if (env[i-1][j] == s):  
                #scissors wins 
                env[i][j] = s
            else:      
                #paper wins 
                env[i-1][j] = p                     
                
        elif(moveValue == 1):  #down
            if (env[i+1][j] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i+1][j] = p 
                
        elif(moveValue == 2):   #left
            if (env[i][j-1] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i][j-1] = p 
                
        elif(moveValue == 3):  #right 
            if (env[i][j+1] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i][j+1] = p 
                
        elif(moveValue == 4):  #up left 
            if (env[i-1][j-1] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i-1][j-1] = p 
                
        elif(moveValue == 5):  #up right 
            if (env[i-1][j+1] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i-1][j+1] = p 
                
        elif(moveValue == 6):  #down left 
            if (env[i+1][j-1] == s): 
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i+1][j-1] = p 
        else:                  #down right
            if (env[i+1][j+1] == s):
                #scissors wins 
                env[i][j] = s
            else: 
                #paper wins 
                env[i+1][j+1] = p 
                
    else: #current is scissors
    
        #if statements -> oponent = rock
        #else statements -> oponent = paper
        
        if (moveValue == 0):   #up
            if (env[i-1][j] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i-1][j] = s
                
        elif(moveValue == 1):  #down
            if (env[i+1][j] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i+1][j] = s
          
        elif(moveValue == 2):  #left
            if (env[i][j-1] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i][j-1] = s
          
        elif(moveValue == 3):  #right 
            if (env[i][j+1] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i][j+1] = s
          
        elif(moveValue == 4):  #up left 
            if (env[i-1][j-1] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i-1][j-1] = s
                
        elif(moveValue == 5):  #up right 
            if (env[i-1][j+1] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i-1][j+1] = s
                
        elif(moveValue == 6):  #down left 
            if (env[i+1][j-1] == r): 
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i+1][j-1] = s
                
        else:                  #down right
            if (env[i+1][j+1] == r):
                #rock wins
                env[i][j] = r
            else:
                #scissors wins
                env[i+1][j+1] = s
         
def analyseHood(current, hood):
    validMoves = []
    case = -1
    
    #check if all neighboors are empty spaces and/or border values and/or current values
    #if yes, perform random move on empty space 
    if (all(element in {0, 1, current} for element in hood)):
        case = 0
        #exclude border values
        for i in range (0, 8, 1):
            if (hood[i] == 0 or hood[i] == current):
                continue
            else:
                validMoves.append(i)
                
    #exclude border values, empty space values and current values
    #keep only opponent elements             
    elif ("r" in hood or "p" in hood or "s" in hood):
        case = 1
        for i in range (0, 8, 1):
            if (hood[i] == 0 or hood[i] == 1 or hood[i] == current):
                continue
            else:
                validMoves.append(i)
                
    return case, validMoves

def newGame(env):
    stop = False
    while(not stop): #runs until all elements are one of a kind -> if stop is True, while stops
        for i in range (1, h-1, 1):      #double for loop scans every possible position in 
            for j in range (1, l-1, 1):  #the free space and it's searching only inside the given borders
                posibleMoves = []
            
                if(env[i][j] == 1): #if selected element is free space
                    continue        #move to the next one
                else:               #selected position is any of three elements
                    hood = getNeighbours(i, j, env) #current element's neighbours
                    case, posibleMoves = analyseHood(env[i][j], hood)
                    
                    if (case == -1): #everything in the hood is same as current
                        continue
                    if (case == 0):  #everything in hood is 0, 1 and/or current 
                        RandomValidMove(i, j, env, posibleMoves)
                    else:            #case = 1, there are opponent values in the hood
                        play(i, j, env, posibleMoves) #play on opponents
                    
                    time.sleep(0.01)
                    printEnvironment(env)
                    #printMap(env)
                    if (checkStop(env) == True):
                        stop = True
                        break
                    
            if stop:
                break
                
newGame(initializeEnvironment())