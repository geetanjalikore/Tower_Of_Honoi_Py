def playMove(fromRod, toRod) :
	if (len(fromRod) == 0):
		print("source rod is underflow")
		return 	
	
	if (len(toRod) == 0) : 
		toRod.append(fromRod.pop())
		return 

	if (fromRod[-1] < toRod[-1]) :
		toRod.append(fromRod.pop())

def startGame(game):
	while(game[3] != [9, 8, 7]):
		source = int(input("Source Rod :"))
		destination = int(input("Destination Rod : "))

		playMove(game[source], game[destination])
		print(f"\n{list(game.values())}\n")


def main():
	game = {1 : [9,8,7], 2: [], 3: []}

	print(f"\n{list(game.values())}\n")
	startGame(game)

main()