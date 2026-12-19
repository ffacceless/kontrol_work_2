class Gain:
	def __init__(self, level):
		if type(level) != int or level < -12 or level > 12 or level % 2 != 0:
			raise ValueError('ошибка')
		self._level = level

	@property
	def level(self):
		return self._level

	@level.setter
	def level(self, value):
		if type(value) != int or value < -12 or value > 12 or value % 2 != 0:
			raise ValueError('неверный уровень')
		self._level = value

	def turn(self, steps):
		if type(steps) != int:
			raise ValueError('не целое')
		new_lvl = self._level + 2 * steps
		if new_lvl < -12 or new_lvl > 12 or new_lvl % 2 != 0:
			raise ValueError('выход за предел')
		self._level = new_lvl

gain = Gain(-8)
gain.turn(3)
assert gain.level == -2
gain.level = 10
gain.turn(1)
assert gain.level == 12
print(gain.level) 