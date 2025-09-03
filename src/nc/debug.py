#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/debug.py

#spacing
DEBUG_TAB = "|  "

#generic object debug output
def debug(e, depth=0):
	depthSpace = DEBUG_TAB * depth
	result = ""

	#null
	if e is None:
		result = "null"

	#dataItem
	elif isinstance(e, dataItem):
		result += "dataItem{\n"
		result += depthSpace + DEBUG_TAB + "type:"  + debug(e.Type,  depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "name:"  + debug(e.name,  depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "value:" + debug(e.value, depth+1) + ",\n"
		result += depthSpace + "}"

	#dataDcl
	elif isinstance(e, dataDcl):
		result += "dataDcl{\n"
		result += depthSpace + DEBUG_TAB + "type:" + debug(e.Type, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "name:" + debug(e.name, depth+1) + ",\n"
		result += depthSpace + "}"

	#call
	elif isinstance(e, call):
		result += "call{\n"
		result += depthSpace + DEBUG_TAB + "name:"   + debug(e.name,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "params:" + debug(e.params, depth+1) + ",\n"
		result += depthSpace + "}"

	#Xif
	elif isinstance(e, Xif):
		result += "Xif{\n"
		result += depthSpace + DEBUG_TAB + "condition:"      + debug(e.condition,      depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "block:"          + debug(e.block,          depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "elifConditions:" + debug(e.elifConditions, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "elifBlocks:"     + debug(e.elifBlocks,     depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "elseBlock:"      + debug(e.elseBlock,      depth+1) + ",\n"
		result += depthSpace + "}"

	#Xfor
	elif isinstance(e, Xfor):
		result += "Xfor{\n"
		result += depthSpace + DEBUG_TAB + "iterVar:"   + debug(e.iterVar,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "condition:" + debug(e.condition, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "operation:" + debug(e.operation, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "block:"     + debug(e.block,     depth+1) + ",\n"
		result += depthSpace + "}"

	#Xwhi
	elif isinstance(e, Xwhi):
		result += "Xwhi{\n"
		result += depthSpace + DEBUG_TAB + "condition:" + debug(e.condition, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "block:"     + debug(e.block,     depth+1) + ",\n"
		result += depthSpace + "}"

	#swiEntry
	elif isinstance(e, swiEntry):
		result += "swiEntry{\n"
		result += depthSpace + DEBUG_TAB + "key:"   + debug(e.key,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "block:" + debug(e.block, depth+1) + ",\n"
		result += depthSpace + "}"

	#Xswi
	elif isinstance(e, Xswi):
		result += "Xswi{\n"
		result += depthSpace + DEBUG_TAB + "condition:" + debug(e.condition, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "entries:"   + debug(e.entries,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "defBlock:"  + debug(e.defBlock,  depth+1) + ",\n"
		result += depthSpace + "}"

	#Xjmp
	elif isinstance(e, Xjmp):
		result += "Xjmp{\n"
		result += depthSpace + DEBUG_TAB + "kind:"     + debug(e.kind,     depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "retValue:" + debug(e.retValue, depth+1) + ",\n"
		result += depthSpace + "}"

	#Dstc
	elif isinstance(e, Dstc):
		result += "Dstc{\n"
		result += depthSpace + DEBUG_TAB + "name:"   + debug(e.name,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "fields:" + debug(e.fields, depth+1) + ",\n"
		result += depthSpace + "}"

	#Dfct
	elif isinstance(e, Dfct):
		result += "Dfct{\n"
		result += depthSpace + DEBUG_TAB + "name:"    + debug(e.name,    depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "retType:" + debug(e.retType, depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "params:"  + debug(e.params,  depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "block:"   + debug(e.block,   depth+1) + ",\n"
		result += depthSpace + "}"

	#atm
	elif isinstance(e, atm):
		result += "atm{\n"
		result += depthSpace + DEBUG_TAB + "id:"   + debug(e.id,   depth+1) + ",\n"
		result += depthSpace + DEBUG_TAB + "data:" + debug(e.data, depth+1) + ",\n"
		result += depthSpace + "}"

	#u1/2/4/8
	elif isinstance(e, u1):
		result = "u1(" + debug(e.value, depth+1) + ")"
	elif isinstance(e, u2):
		result = "u2(" + debug(e.value, depth+1) + ")"
	elif isinstance(e, u4):
		result = "u4(" + debug(e.value, depth+1) + ")"
	elif isinstance(e, u8):
		result = "u8(" + debug(e.value, depth+1) + ")"

	#standard
	elif isinstance(e, list):
		result = "[\n"
		for subE in e:
			result += depthSpace + DEBUG_TAB + debug(subE, depth+1) + ",\n"
		result += depthSpace + "]"
	elif isinstance(e, str):
		result = "\"" + e + "\""
	elif isinstance(e, int):
		result = hex(e)
	elif isinstance(e, bool):
		result = str(e)

	#undefined
	else:
		Err__error("Undefined element to debug: Type \"" + str(type(e)) + "\".")

	#return debug output
	return result



#NC debug output
def NC__debug(ncc):
	result  = "NC__ctx{\n"
	result += DEBUG_TAB + "stcs:"   + debug(ncc.stcs,   1) + ",\n"
	result += DEBUG_TAB + "gblDI:"  + debug(ncc.gblDI,  1) + ",\n"
	result += DEBUG_TAB + "gblAsg:" + debug(ncc.gblAsg, 1) + ",\n"
	result += DEBUG_TAB + "fcts:"   + debug(ncc.fcts,   1) + ",\n"
	result += "}\n"

	#return debug output
	return result










