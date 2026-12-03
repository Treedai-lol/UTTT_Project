import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(root_dir))

#import pandas as pd
from lib import BoardInit,Board
import utils
from time import perf_counter
from MCTS import mcts_search as MCTS
from bots import RandomMover as C
from bots import minimax_move as M
from MCTSEPT import mcts_search as MCTSEPT

def CMiniMini(func1:callable,func2:callable,games:int,dep1:int,dep2:int)->list:
    result = [0,0,0]#func1 win, func2 win, draw
    for i in range(games):
        #print(i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func1(board,depth=dep1)
            if o==2:
                move = func2(board,depth=dep2)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[0]+=1
                break
            if g==2:
                result[1]+=1
                break
            if g==3:
                result[2]+=1
                break
    for i in range(games):
        #print(games+i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func2(board,depth=dep2)
            if o==2:
                move = func1(board,depth=dep1)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[1]+=1
                break
            if g==2:
                result[0]+=1
                break
            if g==3:
                result[2]+=1
                break
    return result
def CMonteMini(func1:callable,func2:callable,games:int,time1:int,dep2:int)->list:
    result = [0,0,0]#func1 win, func2 win, draw
    for i in range(games):
        #print(i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func1(board,time=time1)
            if o==2:
                move = func2(board,depth=dep2)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[0]+=1
                break
            if g==2:
                result[1]+=1
                break
            if g==3:
                result[2]+=1
                break
    for i in range(games):
        #print(games+i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func2(board,depth=dep2)
            if o==2:
                move = func1(board,time=time1)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[1]+=1
                break
            if g==2:
                result[0]+=1
                break
            if g==3:
                result[2]+=1
                break
    return result
def CMonteMonte(func1:callable,func2:callable,games:int,time1:int,time2:int,exp1:int,exp2:int)->list:
    result = [0,0,0]#func1 win, func2 win, draw
    for i in range(games):
        #print(i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func1(board,time=time1,exp=exp1)
            if o==2:
                move = func2(board,time=time2,exp=exp2)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[0]+=1
                break
            if g==2:
                result[1]+=1
                break
            if g==3:
                result[2]+=1
                break
    for i in range(games):
        #print(games+i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func2(board,time=time2,exp=exp2)
            if o==2:
                move = func1(board,time=time1,exp=exp1)
            board.MakeMove(move)
            g = board.GameFinished()
            if g==1:
                result[1]+=1
                break
            if g==2:
                result[0]+=1
                break
            if g==3:
                result[2]+=1
                break
    return result
def main():
    for t1 in [0.002,0.004,0.008,0.016,0.032,0.064,0.128,0.256,0.512]:
        print(CMonteMonte(MCTS,MCTS,50,t1,t1/2,0.5,0.5))
    print("p1 done")
    print(CMonteMini(MCTS,M,50,0.512,3))
    print(CMonteMini(MCTS,M,50,1.024,3))
    print(CMonteMini(MCTS,M,50,0.512,4))
    print(CMonteMini(MCTS,M,50,1.024,4))
    print(CMonteMini(MCTS,M,50,0.512,5))
    print("p2 done")
    print(CMonteMonte(MCTS,MCTSEPT,50,0.256,0.256,0.5,0.5))
    print(CMonteMonte(MCTS,MCTSEPT,50,0.512,0.512,0.5,0.5))
    print(CMonteMonte(MCTS,MCTSEPT,50,1.024,1.024,0.5,0.5))
    print("p3 done")
    for t1 in [0.256,0.512,1.024]:
        for d in [3,4,5]:
            print(t1)
            print(d)
            print(CMonteMini(MCTSEPT,M,50,t1,d))
if __name__ == '__main__':
    t1 = perf_counter()
    main()
    t2 = perf_counter()
    print(t2 - t1)
    """[66, 17, 17]
[73, 20, 7]
[62, 20, 18]
[49, 33, 18]
[57, 30, 13]
[59, 22, 19]
[50, 22, 28]
[62, 19, 19]
[56, 19, 25]
p1 done
[78, 11, 11]
[85, 7, 8]
[62, 15, 23]
[68, 7, 25]
[56, 29, 15]
p2 done
[50, 15, 35]
[42, 20, 38]
[60, 20, 20]
p3 done
0.256
3
[43, 8, 49]
0.256
4
[12, 47, 41]
0.256
5
[32, 48, 20]
0.512
3
[7, 29, 64]
0.512
4
[45, 43, 12]
0.512
5
[75, 25, 0]
1.024
3
[64, 36, 0]"""