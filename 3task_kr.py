class Track:
	def __init__(self, track_id, minutes):
		if type(minutes) != int or minutes <= 0:
			raise ValueError('ошибка')
		self.track_id = track_id
		self.minutes = minutes

class Playlist:
	def __init__(self, limit):
		if type(limit) != int or limit <= 0:
			raise ValueError('ошибка')
		self._limit = limit
		self.tracks = []

	@property
	def limit(self):
		return self._limit

	@property
	def free_time(self):
		s = 0
		for i in range(len(self.tracks)):
			s = s + self.tracks[i].minutes
		return self._limit - s

	def add(self, track):
		for t in self.tracks:
			if t.track_id == track.track_id:
				raise ValueError('уже есть')
		if track.minutes > self.free_time:
			raise ValueError('нет места')
		self.tracks.append(track)

	def play_next(self):
		if len(self.tracks) == 0:
			return None
		first = self.tracks[0]
		self.tracks.pop(0)
		return first

class Radio:
	def __init__(self, limit):
		self.playlist = Playlist(limit)

	def schedule(self, track):
		self.playlist.add(track)

	def broadcast(self):
		return self.playlist.play_next()

radio = Radio(8)
song = Track("A", 3)
radio.schedule(song)
radio.schedule(Track("B", 5))
assert radio.playlist.free_time == 0
assert radio.broadcast() is song
assert radio.playlist.free_time == 3
print(radio.playlist.free_time)



