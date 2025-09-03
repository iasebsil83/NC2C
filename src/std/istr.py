#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< std/istr.py

# ---------------- INDEXED TEXT ----------------

#indexed strings
class istr:
	def __init__(self):
		self.s     = ""
		self.index = -1

	def forward(self, step):
		if (self.index + step) >= len(self.s): #could not forward => ret true
			return True
		self.index += step
		return False

	def inc(self):
		return self.forward(1)

	def get(self):
		return self.s[self.index]

	def set(self):
		return self.s[self.index]

def IStr__fromStr(s):
	i = istr()
	i.s     = s
	i.index = -1
	return i














