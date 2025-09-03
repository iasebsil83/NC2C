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
		self.glbDI  = []
		self.glbAsg = []
		self.fcts   = []



	#general tools
	def getTypeSize(self, Type, name, stcAsU8=False):

		#internal error case
		if Type == NC__TYPE_VOI:
			Err__error("[INTERNAL] Trying to compute size of type \"voi\".")

		#root types
		if Type == NC__TYPE_U1:
			return 1
		elif Type == NC__TYPE_U2:
			return 2
		elif Type == NC__TYPE_U4:
			return 4
		elif Type == NC__TYPE_U8 or stcAsU8: #structure type considerated as pointer => u8 used
			return 8

		#targetting a structure type
		if Type >= len(self.stcs):
			Err__error("Invalid type ID set for element \"" + name + "\".")
		target = self.stcs[Type]

		#computing its size
		size = 0
		for f in target.fields:
			size += self.getTypeSize(f.Type, name + "." + f.name, stcAsU8=True)
		return size












