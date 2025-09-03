#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/units.py

# ---------------- NC UNITS ----------------

#special type IDs
NC__TYPE_UNDEFINED = -1 #invalid value, means that type has not been analyzed yet
NC__TYPE_VOI       = -2
NC__TYPE_U1        = -3
NC__TYPE_U2        = -4
NC__TYPE_U4        = -5
NC__TYPE_U8        = -6



#assignment
#ASG__LITERAL = 0
#ASG__NAME    = 1
#ASG__CALL    = 2



#global data structures
class dataItem:
	def __init__(self):
		self.Cst   = False
		self.Type  = NC__TYPE_UNDEFINED
		self.name  = ""
		self.value = 0
		self.gbl   = True
		self.scope = NC__SCOPE_INVALID
class dataDcl:
	def __init__(self):
		self.Type = NC__TYPE_UNDEFINED
		self.name = ""
class call:
	def __init__(self, name):
		self.name   = name
		self.params = [] #lst[atm]



#specific data structures: EXEs
class Xasg:
	def __init__(self):
		self.size    = 0
		self.src     = None #atm
		self.dstName = ""
class Xif:
	def __init__(self):
		self.condition  = None #atm
		self.block      = [] #lst[atm]
		self.elifBlocks = [] #lst[atm] where each atm is a lst[atm], can be empty
		self.elseBlock  = [] #lst[atm], can be null
class Xfor:
	def __init__(self):
		self.iterVar   = None #dataItem
		self.condition = None #atm
		self.operation = None #atm
		self.block     = [] #lst[atm]
class Xwhi:
	def __init__(self):
		self.condition = None
		self.block     = [] #lst[atm]
class swiEntry:
	def __init__(self):
		self.key   = None #atm
		self.block = []   #lst[atm]
class Xswi:
	def __init__(self):
		self.condition = None #atm
		self.entries   = [] #lst[swiEntry]



#specific data structures: JUMPs
JUMP__BRK = 0
JUMP__CTN = 1
JUMP__RET = 2
class Xjmp:
	def __init__(self, kind, retValue=None):
		self.kind     = kind
		self.retValue = retValue



#specific data structures: DEFs
class Dstc:
	def __init__(self):
		self.name   = ""
		self.fields = [] #lst[dataDcl]
		self.scope  = NC__SCOPE_INVALID
class Dfct:
	def __init__(self):
		self.name       = ""
		self.returnType = NC__TYPE_UNDEFINED
		self.params     = [] #lst[dataDcl]
		self.block      = [] #lst[atm]
		self.scope      = NC__SCOPE_INVALID






# ---------------- ATOMS ----------------

# Atoms are normally useful for strong static typing languages.
# Python manipulates only atom-like elements as variables,
# so actually, we don't need them to make a working program.
#
# I added this tiny overlay in order to facilitate a future
# portability of this program in Z. Atom manipulation is the
# core part of this NC parser so this tiny little change really
# makes a big difference.
#
# Instead of using type() or isinstance() to know the type of
# an NC instruction, we use predefined constants (atom IDs)
# that we manually affect when creating our atoms.
#
# Using that ID, our code can determine what kind of data is
# held in atm.data at runtime, and so, run the appropriate
# execution.

#atoms
ATOM__dataItem = 0
ATOM__dataDcl  = 1
ATOM__call     = 2
#ATOM__Xasg     = 3
ATOM__Xif      = 4
ATOM__Xfor     = 5
ATOM__Xwhi     = 6
ATOM__swiEntry = 7
ATOM__Xswi     = 8
ATOM__Xjmp     = 9
ATOM__Dstc     = 10
ATOM__Dfct     = 11
ATOM__lst_atm  = 12
ATOM__u1       = 13
ATOM__u2       = 14
ATOM__u4       = 15
ATOM__u8       = 16
ATOM__str      = 17
ATOM__atm      = 255

#atom generic type
class atm:
	def __init__(self, id, data):
		self.id   = id
		self.data = data
