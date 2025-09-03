# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< u1248.py

#sizes
SIZE__U1 = 1
SIZE__U2 = 2
SIZE__U4 = 4
SIZE__U8 = 8



#unsigned 1-byte value
class u1:
	def __init__(self, value=0):
		self.value = value & 0xff

	def update(self, newValue):
		self.value = newValue & 0xff

	def toStr(self):
		s = hex(self.value)[2:]
		if self.value < 10:
			return '0' + s
		return s



#unsigned 2-byte value
class u2:
	def __init__(self, value=0):
		self.value = value & 0xffff

	def update(self, newValue):
		self.value = newValue & 0xffff

	def toStr(self):
		return u1(self.value >> 8).toStr() + u1(self.value).toStr()



#unsigned 4-byte value
class u4:
	def __init__(self, value=0):
		self.value = value & 0xffff_ffff

	def update(self, newValue):
		self.value = newValue & 0xffff_ffff

	def toStr(self):
		return u2(self.value >> 16).toStr() + u2(self.value).toStr()



#unsigned 8-byte value
class u8:
	def __init__(self, value=0):
		self.value = value & 0xffff_ffff_ffff_ffff

	def update(self, newValue):
		self.value = newValue & 0xffff_ffff_ffff_ffff

	def toStr(self):
		return u4(self.value >> 32).toStr() + u4(self.value).toStr()




#allowed memory element sizes
def hasUSize(size):
	return size in (SIZE__U1, SIZE__U2, SIZE__U4, SIZE__U8)



#output
def hexOn1(value):
	return u1(value).toStr()

def hexOn2(value):
	return u2(value).toStr()

def hexOn4(value):
	return u4(value).toStr()

def hexOn8(value):
	return u8(value).toStr()








