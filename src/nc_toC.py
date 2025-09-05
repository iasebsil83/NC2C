# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc_toC.py

# ---------------- TOOLS ----------------

#values
def NC__valueToC(valueAtm):
	if valueAtm.id == ATOM__str:
		return valueAtm.data
	elif valueAtm.id in (ATOM__u1, ATOM__u2, ATOM__u4, ATOM__u8):
		return "0x" + valueAtm.data.toStr()
	elif valueAtm.id == ATOM__call:
		return NC__callToC(valueAtm.data)
	else:
		Err__error("Invalid value given as function parameter (found atom ID " + str(valueAtm.id) + ")")

def NC__callToC(Call):
	result = Call.name + "("
	for p in range(len(Call.params)):
		if p != 0:
			result += ","
		result += NC__valueToC(Call.params[p])
	return result + ")"


def NC__asgToC(asg):

	#error cases
	if len(asg.params) != 2:
		Err__error("[INTERNAL] Assigment call must have 2 parameters (" + str(len(asg.params)) + " found).")
	if asg.params[0].id != ATOM__str:
		Err__error("Only allowing assignments into NAMEs for the moment (found atom ID " + str(asg.params[0].id) + ").")

	#check destination type
	if asg.params[0].id != ATOM__str:
		Err__error("Only allowing assignments into NAMEs for the moment.")

	#asg line
	return asg.params[0].data + " = " + NC__valueToC(asg.params[1]) + ";\n"



#execution
def NC__exeToC(exe):

	#case 1: IF
	if exe.id == ATOM__Xif:
		result = "if(" + NC__valueToC(exe.data.condition) + "){\n"
		for e in exe.data.block:
			result += NC__exeToC(e)

		#"elif" additions
		for e in range(len(exe.data.elifConditions)):
			result += "}elif(" + NC__valueToC(exe.data.elifConditions[e]) + "){\n"
			for subE in exe.data.elifBlocks[e]:
				result += NC__exeToC(subE)

		#"else" addition
		if exe.data.elseBlock is not None:
			result += "}else{\n"
			for e in exe.data.elseBlock:
				result += NC__exeToC(e)

		#end of statement
		return result + "}\n"



	#case 2: FOR
	elif exe.id == ATOM__Xfor:
		result = "for(" + exe.data.iterVar.Type + " " + exe.data.iterVar.name + ";" + NC__valueToC(exe.data.condition) + ";" + NC__callToC(exe.data.operation) + "){\n"
		for e in exe.data.block:
			result += NC__exeToC(e)
		return result + "}\n"



	#case 3: WHILE
	elif exe.id == ATOM__Xwhi:
		result = "while(" + NC__valueToC(exe.data.condition) + "){\n"
		for e in exe.data.block:
			result += NC__exeToC(e)
		return result + "}\n"



	#case 4: SWITCH
	elif exe.id == ATOM__Xswi:
		result = "switch(" + NC__valueToC(exe.data.condition) + "){\n"

		#entries
		for entry in exe.data.entries:
			result += "\tcase " + NC__valueToC(entry.key) + ":{\n"
			for e in entry.block:
				result += NC__exeToC(e)
			result += "\t}\n"

		#default case
		if exe.data.defBlock is not None:
			result += "\tdefault:{"
			for e in exe.data.defBlock:
				result += NC__exeToC(e)
			result += "\t}"
		return result + "}\n"



	#case 5: JUMP
	elif exe.id == ATOM__Xjmp:
		if exe.data.kind == JUMP__BRK:
			return "break\n"
		if exe.data.kind == JUMP__CTN:
			return "continue\n"
		return "return " + NC__valueToC(exe.data.retValue) + ";\n"



	#case 6: VFC (including ASG)
	elif exe.id == ATOM__call:
		if exe.data.name[:3] == "asg" and exe.data.name[3] in ('1','2','4','8'):
			return NC__asgToC(exe.data)
		return NC__callToC(exe.data) + ";\n"

	#case 7: data item declaration
	elif exe.id == ATOM__dataItem:
		return exe.data.Type + " " + exe.data.name + ";\n"

	#undefined exe
	Err__error("Undefined exe with atom ID: " + str(exe.id))






# ---------------- EXECUTION ----------------

#main entry point for C conversion
def NC__ctx__toC(ncc):
	result = ""

	#STEP 1: structures declarations
	result += "// ---------------- STC DCL ----------------\n\n"
	for s in ncc.stcs:
		result    += "typedef struct {\n"
		fieldsText = ""
		for f in range(len(s.fields)):
			if f != 0:
				result += ";\n"
			result += "\t" + s.fields[f].Type + " " + s.fields[f].name
		result += "\n} " + s.name + ";\n"



	#STEP 2: global data items
	result += "\n\n\n// ---------------- GBL DATA ITEMS DCL ----------------\n\n"
	for gdi in ncc.gblDI:
		result += gdi.Type + " " + gdi.name + ";\n"



	#STEP 3: global data items assignments
	result += "\n\n\n// ---------------- GBL DATA ITEMS ASG ----------------\n\n"
	for ga in ncc.gblAsg:
		result += NC__asgToC(ga)



	#STEP 5: functions DCL
	result += "\n\n\n// ---------------- GBL DATA ITEMS ASG ----------------\n\n"
	for f in ncc.fcts:

		#return type
		if f.retType == "voi":
			result += "void"
		else:
			result += f.retType

		#parameters
		result += " " + f.name + "("
		for p in range(len(f.params)):
			if p != 0:
				result += ","
			result += f.params[p].Type + " " + f.params[p].name
		result += ") {\n"

		#function content
		for e in f.block:
			result += NC__exeToC(e)
		result += "}\n"

	#C text
	return result
