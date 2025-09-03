# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/parse.py

# ---------------- SPECIFIC UNIT PARSING ----------------

#general error shortcuts
def NC__errorIfGblScope(ncc, gbl):
	if gbl:
		ncc.ctx.error("Unit only allowed in local scope.")

def NC__errorIfLclScope(ncc, gbl):
	if not gbl:
		ncc.ctx.error("Unit only allowed in global scope.")

def lst_atm__getRespectingID(ncc, body, index, targettedID, mustMatch): #!mustMatch = mustNotMatch
	a = body[index]
	if mustMatch:
		if a.id != targettedID:
			ncc.ctx.error(str(index+1) + "th value of unit has an invalid type here (must match ID %d).") #<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< add ID
	else:
		if a.id == targettedID:
			ncc.ctx.error(str(index+1) + "th value of unit has an invalid type here (must NOT match ID %d).") #<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< add ID
	return a



#check declared / undeclared dataItem
def NC__foundDataItemWithName(name, dataItems):
	for di in dataItems:
		if name == di.name:
			return True
	return False

#type name => ID
def NC__getTypeID(ncc, name):
	if name == "GUu1":
		return NC__TYPE_U1
	if name == "GUu2":
		return NC__TYPE_U2
	if name == "GUu4":
		return NC__TYPE_U4
	if name == "GUu8":
		return NC__TYPE_U8

	#check name in declared structures => return it index in list
	for s in range(len(ncc.stcs)):
		if name == ncc.stcs[s].name:
			return s

	#no type found
	ncc.ctx.error("Undefined type \"" + name + "\" neither in (\"GUu1\",\"GUu2\",\"GUu4\",\"GUu8\") or in declared structures.")



#specific parsing: Type structure
def NC__newDef_Structure(ncc, gbl, scope):
	NC__errorIfLclScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance       = Dstc()
	instance.scope = scope

	#mandatory elements
	bodyLength = len(body)
	if bodyLength <= 2:
		ncc.ctx.error("Missing value in structure type declaration (at least 3 required).")

	#name
	a             = lst_atm__getRespectingID(ncc, body, 0, ATOM__str, True)
	instance.name = a.data

	#check fields length: without the beginning name, we must have a pair number of values (=> 2 values per field)
	if bodyLength%2 == 0:
		ncc.ctx.error("Incomplete field in structure type declaration (must have 2 values per field).")
	fieldsNumber = int((bodyLength-1)/2)

	#fields
	instance.fields = []
	for f in range(fieldsNumber):
		dd = dataDcl()

		#read field type
		a       = lst_atm__getRespectingID(ncc, body, 1 + 2*f, ATOM__str, True)
		dd.Type = NC__getTypeID(ncc, a.data)

		#read field name
		a       = lst_atm__getRespectingID(ncc, body, 2 + 2*f, ATOM__str, True)
		dd.name = a.data

		#store field
		instance.fields.append(dd)

	#return as generic atm
	return atm(ATOM__Dstc, instance)



#specific parsing: Function
def NC__newDef_Function(ncc, gbl, scope):
	NC__errorIfLclScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance       = Dfct()
	instance.scope = scope

	#mandatory elements
	bodyLength = len(body)
	if bodyLength <= 2:
		ncc.ctx.error("Missing value in function declaration (at least 3 required).")

	#return type
	a = lst_atm__getRespectingID(ncc, body, 0, ATOM__str, True)
	if a.data == "voi":
		instance.returnType = NC__TYPE_VOI
	else:
		instance.returnType = NC__getTypeID(ncc, a.data)

	#name
	a             = lst_atm__getRespectingID(ncc, body, 1, ATOM__str, True)
	instance.name = a.data

	#block <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
	a              = lst_atm__getRespectingID(ncc, body, bodyLength-1, ATOM__lst_atm, True)
	instance.block = a.data

	#check parameters: without return type, name, and block, we must have a pair number of values (=> 2 values per parameter)
	if bodyLength%2 == 0:
		ncc.ctx.error("Incomplete parameter in function declaration (must have 2 values per parameter).")
	paramsNumber = int((bodyLength-3)/2)

	#params
	instance.params = []
	for p in range(paramsNumber):
		dd = dataDcl()

		#read param type
		a       = lst_atm__getRespectingID(ncc, body, 2 + 2*p, ATOM__str, True)
		dd.type = NC__getTypeID(ncc, a.data)

		#read param name
		a       = lst_atm__getRespectingID(ncc, body, 3 + 2*p, ATOM__str, True)
		dd.name = a.data

		#store param
		instance.params.append(dd)

	#return as generic atm
	return atm(ATOM__Dfct, instance)



#specific parsing: Data item
def NC__newDef_DataItem(ncc, gbl, scope):

	#local / global scope
	if gbl and scope == NC__SCOPE_LOCAL:
		ncc.ctx.error("Cannot declare a local data item in global scope.") #seems obvious
	elif not gbl and scope != NC__SCOPE_LOCAL:
		ncc.ctx.error("Cannot declare a global data item in local scope.") #intern, extern & shared are reserved for global scope (no static definition in functions)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance     = dataItem()
	instance.gbl = gbl

	#mandatory elements
	bodyLength = len(body)
	if bodyLength != 3:
		ncc.ctx.error("Missing value in data item declaration (3 required).")

	#behavior
	a = lst_atm__getRespectingID(ncc, body, 0, ATOM__str, True)
	s = a.data
	if len(s) != 1:
		ncc.ctx.error("Incorect behavior in data item declaration (only 1 character expected).")
	if s[0] == 'c':
		instance.Cst = True
	elif s[0] == 'v':
		instance.Cst = False
	else:
		ncc.ctx.error("Incorect behavior in data item declaration ('c' or 'v' expected).")

	#type
	a             = lst_atm__getRespectingID(ncc, body, 1, ATOM__str, True)
	instance.type = NC__getTypeID(ncc, a.data)

	#name
	a             = lst_atm__getRespectingID(ncc, body, 2, ATOM__str, True)
	instance.name = a.data

	#check whether name is already taken by a global resource
	if gbl:
		if NC__foundDataItemWithName(instance.name, ncc.gblDI):
			ncc.ctx.error("Already have a global declared data item \"" + instance.name + "\".")

	#return as generic atm
	return atm(ATOM__dataItem, instance)



'''
#specific parsing: Assignment
def NC__newExe__Assignment(ncc, gbl):

	#create instance
	instance = Xasg()

	#assignment size
	if ctx.inc():
		ncc.ctx.error("Missing size information in assignment (1,2,4,8).")
	c = ctx.get()
	if c not in ('1', '2', '4', '8'):
		ncc.ctx.error("Invalid size given in assignment (only '1','2','4','8' allowed).")
	instance.size = c - ord('0')

	#assignment kind: literal or name
	asgKind = ASG__CALL
	if ctx.inc():
		ncc.ctx.error("Missing assignment kind after size ('l', 'n' or 'c').")
	c = ctx.get()
	if c == 'l':
		asgKind = ASG__LITERAL
	elif c == 'n':
		asgKind = ASG__NAME
	elif c != 'c':
		ncc.ctx.error("Invalid assignment kind given after size (only 'l', 'n' or 'c' allowed).")

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#mandatory elements
	bodyLength = len(body)
	if bodyLength != 2:
		ncc.ctx.error("Missing value in ASSIGNMENT (2 required).")

	#1:destination name
	instance.dstName = lst_atm__getRespectingID(ncc, body, 0, ATOM__str, True)

	#check it in declared list
	if not NC__foundDataItemWithName(instance.dstName, ncc.gblDI):
		ncc.ctx.error("Assigning to undeclared data item \"" + instance.dstName + "\".")

	#2:source value (literal)
	if asgKind == ASG__LITERAL:
		requiredAtmID = ATOM__atm #default value doesn't matter
		if instance.size == 1:
			requiredAtmID = ATOM__u1
		elif instance.size == 2:
			requiredAtmID = ATOM__u2
		elif instance.size == 4:
			requiredAtmID = ATOM__u4
		elif instance.size == 8:
			requiredAtmID = ATOM__u8
		instance.src = lst_atm__getRespectingID(ncc, body, 1, requiredAtmID, True)

	#2:source value (name)
	elif asgKind == ASG__NAME:
		instance.src = lst_atm__getRespectingID(ncc, body, 1, ATOM__str, True)

		#check it in declared list
		if not NC__foundDataItemWithName(instance.src.data, ncc.gblDI):
			ncc.ctx.error("Assigning to " + instance.dstName + " from undeclared data item \"" + instance.src.data + "\".")

	#2:source value (call)
	else:
		instance.src = lst_atm__getRespectingID(ncc, body, 1, ATOM__call, True)

	#return as generic atm
	return atm(ATOM__Xasg, instance)
'''



#specific parsing: If
def NC__newExe__If(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance            = Xif()
	instance.elifBlocks = []
	instance.elseBlock  = None

	#mandatory elements
	bodyLength = len(body)
	if bodyLength < 2:
		ncc.ctx.error("Missing value in IF statement (at least 2 required).")

	#1:condition (can be anything but a subcontent)
	instance.condition = lst_atm__getRespectingID(ncc, body, 0, ATOM__lst_atm, False)

	#2:first block <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
	a              = lst_atm__getRespectingID(ncc, body, 1, ATOM__lst_atm, True)
	instance.block = a.data

	#additionnal block(s)
	bodyIndex    = 2
	textContent  = ""
	currentBlock = [] #lst[atm]
	while bodyIndex < bodyLength:
		if instance.elseBlock is not None:
			ncc.ctx.error("Cannot have another IF additionnal block after ELSE.")

		#elif-else indicator (just extracting it for the moment)
		a           = lst_atm__getRespectingID(ncc, body, bodyIndex, ATOM__str, True)
		textContent = a.data
		bodyIndex  += 1

		#associated subcontent
		if bodyIndex >= bodyLength:
			ncc.ctx.error("Missing associated subcontent in IF additionnal block.")
		currentBlock = lst_atm__getRespectingID(ncc, body, bodyIndex, ATOM__lst_atm, True) # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
		bodyIndex   += 1

		#now, analyse indicator
		if len(textContent) != 1:
			ncc.ctx.error("Expected value of only 1 character in additionnal IF block.")
		if textContent[0] == 'i':
			instance.elifBlocks.append(currentBlock)
		elif textContent[0] == 'e':
			instance.elseBlock = currentBlock
		else:
			ncc.ctx.error("Expected value \"i\" or \"e\" in additionnal IF block.")

	#return as generic atm
	return atm(ATOM__Xif, instance)



#specific parsing: For
def NC__newExe__For(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance             = Xfor()
	instance.iterVar     = dataItem()
	instance.iterVar.Cst = False
	instance.iterVar.gbl = False

	#mandatory elements
	bodyLength = len(body)
	if bodyLength != 6:
		ncc.ctx.error("Missing value in FOR statement (6 required).")

	#1:iterVar type
	a                     = lst_atm__getRespectingID(ncc, body, 0, ATOM__str, True)
	instance.iterVar.type = NC__getTypeID(ncc, a.data)

	#2:iterVar name
	a                     = lst_atm__getRespectingID(ncc, body, 1, ATOM__str, True)
	instance.iterVar.name = a.data

	#3:iterVar value (can be anything but a subcontent)
	instance.iterVar.value = lst_atm__getRespectingID(ncc, body, 2, ATOM__lst_atm, False)

	#4:condition (same)
	instance.condition = lst_atm__getRespectingID(ncc, body, 3, ATOM__lst_atm, False)

	#5:operation (same)
	instance.operation = lst_atm__getRespectingID(ncc, body, 4, ATOM__lst_atm, False)

	#6:block <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
	a              = lst_atm__getRespectingID(ncc, body, 5, ATOM__lst_atm, True)
	instance.block = a.data

	#return as generic atm
	return atm(ATOM__Xfor, instance)



#specific parsing: While
def NC__newExe__While(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance = Xwhi()

	#mandatory elements
	bodyLength = len(body)
	if bodyLength != 2:
		ncc.ctx.error("Missing value in WHILE statement (2 required).")

	#1:condition (can be anything but a subcontent)
	instance.condition = lst_atm__getRespectingID(ncc, body, 0, ATOM__lst_atm, False)

	#2:block <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
	a              = lst_atm__getRespectingID(ncc, body, 1, ATOM__lst_atm, True)
	instance.block = a.data

	#return as generic atm
	return atm(ATOM__Xwhi, instance)



#specific parsing: Switch
def NC__newExe__Switch(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#create instance
	instance         = Xswi()
	instance.entries = []

	#mandatory elements
	bodyLength = len(body)
	if bodyLength < 2:
		ncc.ctx.error("Missing value in SWITCH statement (at least 2 required).")

	#1:condition (can be anything but a subcontent)
	instance.condition = lst_atm__getRespectingID(ncc, body, 0, ATOM__lst_atm, False)

	#additionnal block(s)
	bodyIndex    = 1
	currentBlock = [] #lst[atm]
	while bodyIndex < bodyLength:
		s = swiEntry()

		#key (can be anything but a subcontent)
		s.key      = lst_atm__getRespectingID(ncc, body, bodyIndex, ATOM__lst_atm, False)
		bodyIndex += 1

		#associated subcontent
		if bodyIndex >= bodyLength:
			ncc.ctx.error("Missing associated subcontent in SWITCH case.")
		s.block    = lst_atm__getRespectingID(ncc, body, bodyIndex, ATOM__lst_atm, True) # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< DONT CHECK INSIDE BLOCKS FOR THE MOMENT
		bodyIndex += 1

		#store entry
		instance.entries.append(s)

	#return as generic atm
	return atm(ATOM__Xswi, instance)



#specific parsing: Break
def NC__newExe__Break(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl);

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#must have no value
	if len(body) != 0:
		ncc.ctx.error("Found value(s) in BREAK statement (nothing expected).")

	#return as generic atm
	return atm(ATOM__Xjmp, Xjmp(JUMP__BRK))



#specific parsing: Continue
def NC__newExe__Continue(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#must have no value
	if len(body) != 0:
		ncc.ctx.error("Found value(s) in CONTINUE statement (nothing expected).")

	#return as generic atm
	return atm(ATOM__Xjmp, Xjmp(JUMP__CTN))



#specific parsing: Return
def NC__newExe__Return(ncc, gbl):
	NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#can only have 1 value, or nothing at all
	bodyLength = len(body)
	if bodyLength > 1:
		ncc.ctx.error("Too much value(s) in RETURN statement (maximum 1 allowed).")

	#return value given (can be anything but a subcontent)
	retValue = None
	if bodyLength == 1:
		retValue = lst_atm__getRespectingID(ncc, body, 0, ATOM__lst_atm, False)

	#return as generic atm
	return atm(ATOM__Xjmp, Xjmp(JUMP__RET, retValue))



#specific parsing: Void-returning Function Call
def NC__newExe__VFC(ncc, gbl):
	#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< AFFECTS ASG CALLS
	#NC__errorIfGblScope(ncc, gbl)

	#read value list given with NC instruction
	body = []
	Value__readWholeInstructionBody(ncc, body, False)

	#must have one value only (call)
	if len(body) != 1:
		ncc.ctx.error("One and only one value expected in VFC statement (got " + str(len(body)) + ").")

	#get call value
	a = lst_atm__getRespectingID(ncc, body, 0, ATOM__call, True)

	#special calls: ASG
	notAsg = True
	if len(a.data.name) == 4:
		if a.data.name.startswith("asg") and a.data.name[3] in ('1','2','4','8'):
			notAsg = False
	if notAsg:
		NC__errorIfGblScope(ncc, gbl)

	#return as generic atm
	return a






# ---------------- MAIN EXECUTION ----------------

#redirection from any NC unit to its specific parsing function
def NC__parseOne(ncc, gbl):

	#read next useful character
	while True:
		if ncc.ctx.inc():
			return None #no more unit to read
		c = ncc.ctx.get()   #null means end-of-program OR end-of-subcontent if global=false

		#skip beginning indent or line feed
		if c != '\t' and c != '\n':
			break

	#1st rank : ROLE

	#DEF
	if c == 'd':

		#2nd rank : DEF SCOPE
		if ncc.ctx.inc():
			ncc.ctx.error("Missing DEF SCOPE.")
		c = ncc.ctx.get()
		scope = NC__SCOPE_INVALID
		if c == 'i':
			scope = NC__SCOPE_INTERN
		elif c == 'x':
			scope = NC__SCOPE_EXTERN
		elif c == 's':
			scope = NC__SCOPE_SHARED
		elif c == 'l':
			scope = NC__SCOPE_LOCAL
		else:
			ncc.ctx.error("Invalid DEF SCOPE given.")

		#3rd rank : DEF SCOPE KIND
		if ncc.ctx.inc():
			ncc.ctx.error("Missing DEF SCOPE KIND.")
		c = ncc.ctx.get()
		if c == 's':
			return NC__newDef_Structure(ncc, gbl, scope)
		elif c == 'f':
			return NC__newDef_Function( ncc, gbl, scope)
		elif c == 'd':
			return NC__newDef_DataItem( ncc, gbl, scope)
		else:
			ncc.ctx.error("Missing DEF SCOPE KIND.")



	#EXE
	elif c == 'x':

		#2nd rank : EXE STATEMENT
		if ncc.ctx.inc():
			ncc.ctx.error("Invalid DEF SCOPE given.")
		c = ncc.ctx.get()
#		if c == 'a':
#			return NC__newExe__Assignment(ncc, gbl, declaredDataItems)
		if c == 'i':
			return NC__newExe__If(        ncc, gbl)
		elif c == 'f':
			return NC__newExe__For(       ncc, gbl)
		elif c == 'w':
			return NC__newExe__While(     ncc, gbl)
		elif c == 's':
			return NC__newExe__Switch(    ncc, gbl)
		elif c == 'b':
			return NC__newExe__Break(     ncc, gbl)
		elif c == 'c':
			return NC__newExe__Continue(  ncc, gbl)
		elif c == 'r':
			return NC__newExe__Return(    ncc, gbl)
		elif c == 'v':
			return NC__newExe__VFC(       ncc, gbl)
		else:
			ncc.ctx.error("Invalid EXE STATEMENT given.")



	#end of local subcontent
	elif c == '}':
		if gbl:
			ncc.ctx.error("Can't have end-of-local-subcontent '}' in global scope.")
		return None #special value meaning end-of-subcontent

	#undefined
	else:
		ncc.ctx.error("Invalid ROLE given.")

	#should never be executed
	#<<<<<<<<<<<<<<<<<<<<< internal error to put here
	return None



#parsing entry point
def NC__parse(ctx):

	#create an empty NC context
	ncc = NC__ctx(ctx)

	#parse NC units until end-of-program
	while True:
		a = NC__parseOne(ncc, True)

		#reached end-of-program
		if a is None:
			break

		#add NC instruction as: structure declaration
		if a.id == ATOM__Dstc:
			ncc.stcs.append(a.data)

		#add NC instruction as: global data item declaration
		elif a.id == ATOM__dataItem:
			ncc.gblDI.append(a.data)

		#add NC instruction as: assignment (only calls allowed in global scope)
		elif a.id == ATOM__call:
			ncc.gblAsg.append(a.data)

		#add NC instruction as: function declaration
		elif a.id == ATOM__Dfct:
			ncc.fcts.append(a.data)

		#unable to add NC instruction
		else:
			ncc.ctx.error("Instruction not allowed in global scope.")

	#return completed NC context
	return ncc
