import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(root_dir))

#import pandas as pd
from lib import BoardInit,Board
import utils
from time import perf_counter
from eval import Eval
from bots import evaluate_board
from bots import RandomMover as Random
from bots import minimax_move as minimax
from MCTS import mcts_search as MCTS
from MCTSn import mcts_search as MCTSN
from MCTSEPT import mcts_search as MCTSEPT
from MCTSEPTn import mcts_search as MCTSEPTN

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
def CMonteMonte(func1:callable,func2:callable,games:int,time1:int,time2:int,eptd1)->list:
    result = [0,0,0]#func1 win, func2 win, draw
    for i in range(games):
        #print(i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = func1(board,time=time1,eptd=eptd1)
            if o==2:
                move = func2(board,time=time2)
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
                move = func2(board,time=time2)
            if o==2:
                move = func1(board,time=time1,eptd=eptd1)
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
def CMNMN(games:int,n:int):
    result = [0,0,0]#func1 win, func2 win, draw
    for i in range(games):
        #print(i+1)
        board = BoardInit()
        while True:
            #board.PrintBoard()
            o = board.player
            if o==1:
                move = MCTSN(board,n)
            if o==2:
                move = MCTSEPTN(board,n)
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
                move = MCTSEPTN(board,n)
            if o==2:
                move = MCTSN(board,n)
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
def RR():
        board = BoardInit()
        while True:
            board.PrintBoard()
            print(Eval(board))
            print(evaluate_board(board,5))
            move = MCTS(board,0.256)
            board.MakeMove(move)
            g = board.GameFinished()
            if g!=0:
                break
def main():
    while True:
        print(CMNMN(1,300))
if __name__ == '__main__':
    t1 = perf_counter()
    main()
    t2 = perf_counter()
    print(t2 - t1)