#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/context.py

# ---------------- NC ----------------

#NC syntax
NC__NAME_LENGTH_MAX = 64 #this long: abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghabcd

#scopes
NC__SCOPE_INVALID = 0
NC__SCOPE_INTERN  = 1
NC__SCOPE_EXTERN  = 2
NC__SCOPE_SHARED  = 3
NC__SCOPE_LOCAL   = 4



#main instance
class NC__ctx:
	def __init__(self, ctx):

		#real text parsing
		self.ctx = ctx

		#abstract code content (parsing result)
		self.stcs   = []
		self.gblDI  = []
		self.gblAsg = []
		self.fcts   = []








