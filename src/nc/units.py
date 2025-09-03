#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/units.py

# ---------------- NC UNITS ----------------

#global data structures
class dataItem:
	def __init__(self):
		self.Cst   = False
		self.Type  = ""
		self.name  = ""
		self.value = 0
		self.gbl   = True
		self.scope = NC__SCOPE_INVALID
class dataDcl:
	def __init__(self):
		self.Type = ""
		self.name = ""
class call:
	def __init__(self, name):
		self.name   = name
		self.params = [] #lst[atm]



#specific data structures: EXEs
class Xif:
	def __init__(self):
		self.condition      = None #atm
		self.block          = [] #lst[atm]
		self.elifConditions = [] #lst[atm], can be empty
		self.elifBlocks     = [] #lst[atm] where each atm is a lst[atm], can be empty
		self.elseBlock      = [] #lst[atm], can be null
class Xfor:
	def __init__(self):
		self.iterVar   = None #dataItem
		self.condition = None #atm
		self.operation = None #call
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
		self.defBlock  = [] #lst[atm]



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
		self.name    = ""
		self.retType = ""
		self.params  = [] #lst[dataDcl]
		self.block   = [] #lst[atm]
		self.scope   = NC__SCOPE_INVALID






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
ATOM__dataItem = 0x01
ATOM__dataDcl  = 0x02
ATOM__call     = 0x03
ATOM__Xif      = 0x04
ATOM__Xfor     = 0x05
ATOM__Xwhi     = 0x07
ATOM__swiEntry = 0x08
ATOM__Xswi     = 0x09
ATOM__Xjmp     = 0x0a
ATOM__Dstc     = 0x0b
ATOM__Dfct     = 0x0c
ATOM__lst_atm  = 0x0d
ATOM__u1       = 0x0e
ATOM__u2       = 0x0f
ATOM__u4       = 0x10
ATOM__u8       = 0x11
ATOM__str      = 0x12
ATOM__atm      = 0xff

#atom generic type
class atm:
	def __init__(self, id, data):
		self.id   = id
		self.data = data
