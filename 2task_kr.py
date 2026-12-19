class Answer:
	def __init__(self, points):
		if type(points) != int or points <= 0:
			raise ValueError('ошибка')
		self.points = points

	def score(self):
		return self.points

class FastAnswer(Answer):
	def __init__(self, points, bonus):
		super().__init__(points)
		self.bonus = bonus

	def score(self):
		return self.points + self.bonus

class HintAnswer(Answer):
	def __init__(self, points, penalty):
		super().__init__(points)
		self.penalty = penalty

	def score(self):
		res = self.points - self.penalty
		if res < 0:
			return 0
		return res

class Scoreboard:
	def __init__(self):
		self.answers = []

	def add(self, answer):
		self.answers.append(answer)

	def total(self):
		s = 0
		for i in range(len(self.answers)):
			s = s + self.answers[i].score()
		return s

board = Scoreboard()
board.add(FastAnswer(5, 2))
board.add(HintAnswer(3, 5))
assert board.total() == 7
print(board.total())