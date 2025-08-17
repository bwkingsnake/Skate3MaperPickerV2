import random
import os

logo = r"""
  __  __               _____ _      _             
 |  \/  |             |  __ (_)    | |            
 | \  / | __ _ _ __   | |__) |  ___| | _____ _ __ 
 | |\/| |/ _` | '_ \  |  ___/ |/ __| |/ / _ \ '__|
 | |  | | (_| | |_) | | |   | | (__|   <  __/ |   
 |_|  |_|\__,_| .__/  |_|   |_|\___|_|\_\___|_|   
              | |                                 
              |_|                                 
"""   

oneUpMaps: str = ["Aletown","Art it Up", "Battle of Haystings","Black Box","Chaan Center","Hawaii Five Up","Maloof NY","Observe This","Park N' Play","Quarry Cacciatore","Sanitori","To The Streets","Tresouta","Spillage"]
spotBattleMaps: str = ["Aletown Alley","Bricklynn Bank Sesh","Danny's Pool","D.I.Y.","GiVeR Fest","Garden Rail","Haystings Battle","Kube Bowl","Naval Assault","Magic Rails","Megapark","Memorial Drop","Money Banks","Slappy's Car Lot","Raffatran","Rosalita Park","Sherwin Pool","Streets of Marraffa","The Butt","The Carvatron","The Dark Box,","The Ditch","Twin Pools"]
revertMaps: str = ["Arbor Ledge","Bump Riser","Concrete Playground","Drainage Ditch","Ender's Stair","Grinds of Destiny","Library Exit","Maloof Edge","Park This","Planter Madness","Splitter","Stadium Bank","The Kink","The Ninth Dimension","The Wall","Twin Spires","Wrong Hole"]

def clearScreen():
    os.system('cls')


def getRandomMap(list:str):
    map :str = random.choice(list)
    return map

def getBool(text:str):
    while True:
        userInput = int(input(text))
        if userInput == 1:
            return True
        elif userInput == 0:
            return False
        else:
            print("(Invalid Input) Please Enter Either 0 or 1")

def getMapPool(spotMapsEnabled :bool,oneUpMapsEnabled :bool, revertMapsEnabled :bool):

    mapPool = []

    if spotMapsEnabled == True:
        for map in spotBattleMaps:
            mapPool.append(map)
    
    if oneUpMapsEnabled == True:
        for map in oneUpMaps:
            mapPool.append(map)
       
    
    if revertMapsEnabled == True:
        for map in revertMaps:
            mapPool.append(map)
       
    return mapPool

def getGameMode(randomMap):

    for map in oneUpMaps:
        if randomMap == map:
            gamemode :str = "OneUp"
            return gamemode
    
    for map in spotBattleMaps:
        if randomMap == map:
            gamemode :str = "SpotBattle"
            return gamemode
    
    for map in revertMaps:
        if randomMap == map:
            gamemode :str = "Reverting"
            return gamemode

def printDebugInfo(trueRandomEnabled, spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled):
    clearScreen()
    print(f"trueRandomEnabled = ({trueRandomEnabled})")
    print(f"spotMapsEnabled = ({spotMapsEnabled})")
    print(f"oneUpMapsEnabled= ({oneUpMapsEnabled})")
    print(f"RevertMapsEnabled = ({revertMapsEnabled})")
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print(logo)
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

      
def main():
    
    trueRandomEnabled :bool = getBool("Do You Want TrueRandom Enabled? Please enter 0 for no and 1 for yes : ")
    clearScreen()
    spotMapsEnabled :bool = getBool("Do You Want Spot Maps Enabled? Please enter 0 for no and 1 for yes : ")
    clearScreen()
    oneUpMapsEnabled :bool = getBool("Do You Want OneUp Maps Enabled? Please enter 0 for no and 1 for yes : ")
    clearScreen()
    revertMapsEnabled :bool = getBool("Do You Want Revert Maps Enabled? Please enter 0 for no and 1 for yes : ")
    clearScreen()

    if trueRandomEnabled == True:
        while True:

            printDebugInfo(trueRandomEnabled, spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled,)

            mapPool :str = getMapPool(spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled)
            randomMap :str = getRandomMap(mapPool)
            gameMode :str = getGameMode(randomMap)
            print(f"{(gameMode)} | {randomMap}!")

            input()
    elif trueRandomEnabled == False:

        mapPool = list(getMapPool(spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled))

        while True:

            printDebugInfo(trueRandomEnabled, spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled,)
            print(len(mapPool))
           
            if len(mapPool) <= 0:
                mapPool = getMapPool(spotMapsEnabled, oneUpMapsEnabled, revertMapsEnabled)
                
            randomMap :str = getRandomMap(mapPool)
            mapPool.remove(randomMap)
            gameMode :str = getGameMode(randomMap)
            print(f"{(gameMode)} | {randomMap}!")

            input()

if __name__=='__main__':
    main()
