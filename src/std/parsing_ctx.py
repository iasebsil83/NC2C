#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< std/parsing_ctx.py

# ---------------- PARSING ----------------

#parsing ctx
class Parsing_ctx:
	def __init__(self, filename, content):
		self.filename   = filename
		self.lineNbr    = 1
		self.colmNbr    = 0
		self.icontent   = IStr__fromStr(content)
		self.detectedLF = False

	def get(self):
		return self.icontent.get()

	def inc(self):
		if self.icontent.inc():
			return True #can't go further => can't go further

		#last character was a line feed => update line indicators
		if self.detectedLF:
			self.detectedLF = False
			self.lineNbr   += 1
			self.colmNbr    = 0

		#LF behavior
		if self.icontent.get() == '\n':
			self.detectedLF = True

		#regular behavior
		self.colmNbr += 1
		return False

	def toStr(self):
		return self.filename + ':' + str(self.lineNbr) + ':' + str(self.colmNbr)

	def copy(self):
		ctx2                = Parsing_ctx(self.filename, self.icontent.s)
		ctx2.lineNbr        = self.lineNbr
		ctx2.colmNbr        = self.colmNbr
		ctx2.icontent.index = self.icontent.index
		return ctx2

	def printLineIndicator(self):
		print(self.toStr())
		content = self.icontent.s

		#set beginning & end of line
		if self.icontent.index == -1:
			begIndex = 0 #invalid value (istr starting index)
			endIndex = 0
		else:
			begIndex = self.icontent.index - (self.colmNbr-1)
			endIndex = self.icontent.index
		if begIndex > endIndex: #that mean we are in the first line (cannot subtract columnNbr)
			begIndex = 0

		#read to get real end of line
		while endIndex < len(content):
			if content[endIndex] == '\n':
				break
			endIndex += 1

		#print full line
		rawConcernedLine = exactSub(content, begIndex, endIndex-1)
		concernedLine    = str__expandTabs(rawConcernedLine, Term__TAB_LENGTH)
		print(concernedLine)

		#prepare position indicator
		realColmNbr       = (Term__TAB_LENGTH-1) * rawConcernedLine.count('\t') + self.colmNbr
		positionIndex     =  realColmNbr - 1
		positionIndicator = ""
		for i in range(positionIndex):
			positionIndicator += '-'
		positionIndicator += '^'

		#print position indicator
		print(positionIndicator)

	def error(self, msg):
		#print("lineNbr:" + str(self.lineNbr))
		#print("colmNbr:" + str(self.colmNbr))
		#print("index:" + str(self.icontent.index))
		#print("content:\"" + self.icontent.s[:100] + "...\"")
		self.printLineIndicator()
		Err__error(msg)













