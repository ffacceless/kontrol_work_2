class Host:
	def __init__(self, host_id):
		self.host_id = host_id

class Show:
	def __init__(self, show_id):
		self.show_id = show_id
		self.hosts = []

class Studio:
	def __init__(self):
		self.hosts = []
		self.shows = []

	def add_host(self, host):
		for h in self.hosts:
			if h.host_id == host.host_id:
				raise ValueError('уже есть')
		self.hosts.append(host)

	def add_show(self, show):
		for s in self.shows:
			if s.show_id == show.show_id:
				raise ValueError('уже есть')
		self.shows.append(show)

	def join(self, host_id, show_id):
		host = None
		for h in self.hosts:
			if h.host_id == host_id:
				host = h
		show = None
		for s in self.shows:
			if s.show_id == show_id:
				show = s
		if host == None or show == None:
			raise ValueError('не найдено')
		if host in show.hosts:
			raise ValueError('уже в шоу')
		if len(show.hosts) >= 2:
			raise ValueError('максимум 2')
		show.hosts.append(host)

	def leave(self, host_id, show_id):
		host = None
		for h in self.hosts:
			if h.host_id == host_id:
				host = h
		show = None
		for s in self.shows:
			if s.show_id == show_id:
				show = s
		if host == None or show == None:
			raise ValueError('не найдено')
		if host not in show.hosts:
			raise ValueError('нет в шоу')
		show.hosts.remove(host)

	def shows_for(self, host_id):
		host = None
		for h in self.hosts:
			if h.host_id == host_id:
				host = h
		if host == None:
			raise ValueError('не найдено')
		res = []
		for s in self.shows:
			if host in s.hosts:
				res.append(s)
		return res

studio = Studio()
studio.add_host(Host("H1"))
morning = Show("M")
evening = Show("E")
studio.add_show(morning)
studio.add_show(evening)
studio.join("H1", "E")
studio.join("H1", "M")
assert studio.shows_for("H1") == [morning, evening]
studio.leave("H1", "M")
assert studio.shows_for("H1") == [evening]
print(len(studio.shows_for("H1")))

