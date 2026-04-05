from collections import defaultdict
class Leaderboard:

    def __init__(self):
        self.players = defaultdict(int)
        
    def addScore(self, playerId: int, score: int) -> None:
        self.players[playerId] += score
        print(self.players)
        

    def top(self, K: int) -> int:
        print(self.players.values())
        scores = list(self.players.values())
        scores.sort(reverse=True)
        return sum(scores[:K])
        

    def reset(self, playerId: int) -> None:
        self.players[playerId] = 0
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
