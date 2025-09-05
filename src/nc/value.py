#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/value.py

# ---------------- SPECIFIC ----------------

#u1
def Value__parseU1_error(ncc):
	ncc.ctx.error("Not enough character to parse u1 (2 hex required after '1' delimiter).")

def Value__parseU1(ncc):
	expectedStr = ""

	#read expected sequence (2 characters)
	for a in range(2):
		if ncc.ctx.inc():
			Value__parseU1_error(ncc)
		expectedStr += ncc.ctx.get()

	#parse literal
	return atm(ATOM__u1, str__hex_toU1(expectedStr))



#u2
def Value__parseU2_error(ncc):
	ncc.ctx.error("Not enough character to parse u2 (4 hex required after '2' delimiter).")

def Value__parseU2(ncc):
	expectedStr = ""

	#read expected sequence (4 characters)
	for a in range(4):
		if ncc.ctx.inc():
			Value__parseU2_error(ncc)
		expectedStr += ncc.ctx.get()

	#parse literal
	return atm(ATOM__u2, str__hex_toU2(expectedStr))



#u4
def Value__parseU4_error(ncc):
	ncc.ctx.error("Not enough character to parse u4 (8 hex required after '4' delimiter).")

def Value__parseU4(ncc):
	expectedStr = ""

	#read expected sequence (8 characters)
	for a in range(8):
		if ncc.ctx.inc():
			Value__parseU4_error(ncc)
		expectedStr += ncc.ctx.get()

	#parse literal
	return atm(ATOM__u4, str__hex_toU4(expectedStr))



#u8
def Value__parseU8_error(ncc):
	ncc.ctx.error("Not enough character to parse u8 (16 hex required after '8' delimiter).")

def Value__parseU8(ncc):
	expectedStr = ""

	#read expected sequence (16 characters)
	for a in range(16):
		if ncc.ctx.inc():
			Value__parseU8_error(ncc)
		expectedStr += ncc.ctx.get()

	#parse literal
	return atm(ATOM__u8, str__hex_toU8(expectedStr))



#subcontent
def Value__parseSubcontent(ncc):
	subcontent = []

	#read NC instructions until end-of-subcontent
	while True:
		a = NC__parseOne(ncc, False)

		#reached end-of-subcontent
		if a is None:
			break

		#add NC instruction
		subcontent.append(a)

	#return as atm
	return atm(ATOM__lst_atm, subcontent)



#call
def Value__parseCall(ncc, name):
	c = call(name)
	Value__readWholeInstructionBody(ncc, c.params, True) #call params can be empty at the end

	#return as atm
	return atm(ATOM__call, c)



#name (return true if reached end of instruction)
def Value__parseName(ncc, body, inCall):
	inName           = True
	maxLengthReached = False
	EOI              = False #End-Of-Instruction flag. It becomes End-Of-Call flag if inCall

	#prepare NAME storage
	name   = istr()
	name.s = ncc.ctx.get()
	name.inc()

	#read NAME
	while inName:
		if ncc.ctx.inc():
			break
		c = ncc.ctx.get()

		#LOOK FOR END DELIMITER (different cases)



		#case 1: end-of-instruction => set EOI flag and then continue as it was end-of-name
		if c == '\n':
			if not inCall:
				EOI = True

			#transfer stored NAME into final result
			body.append( atm(ATOM__str, exactSub(name.s, 0, name.index)) )

			#continue the right way (return)
			inName = False #<=> return



		#case 2: end-of-name (almost the same behavior)
		elif c == ':':

			#transfer stored NAME into final result
			body.append( atm(ATOM__str, exactSub(name.s, 0, name.index)) )

			#continue the right way (return)
			inName = False #<=> return



		#case 3: start a new subcontent
		elif c == '{':
			if inCall:
				ncc.ctx.error("Subcontents are not allowed in call parameters.")

			#transfer stored NAME into final result
			body.append( atm(ATOM__str, exactSub(name.s, 0, name.index)) )

			#continue parsing the right way (parseSubcontent, return)
			body.append(Value__parseSubcontent(ncc))
			inName = False #<=> return



		#case 4: start a new call
		elif c == '(':

			#continue parsing on the right way (parseCall, return)
			body.append( Value__parseCall(ncc, exactSub(name.s, 0, name.index)) ) #call name given as parameter
			inName = False #<=> return



		#case 5: end-of-call
		elif c == ')':
				if not inCall:
					ncc.ctx.error("Can't have end-of-call outside a call.")

				#transfer stored NAME into final result
				body.append( atm(ATOM__str, exactSub(name.s, 0, name.index)) )

				#continue parsing the right way
				EOI    = True
				inName = False #<=> return



		#no delimiter => regular part of the name
		else:
			ordC = ord(c)
			if (ordC >= ord('a') and ordC <= ord('z')) or (ordC >= ord('A') and ordC <= ord('Z')) or (ordC >= ord('0') and ordC <= ord('9')) or c in ('_', '.'): #NAMEs charset
				if maxLengthReached:
					ncc.ctx.error("Too much characters in NAME.")
				name.s += c
				name.inc()
				if len(name.s) == NC__NAME_LENGTH_MAX:
					maxLengthReached = True
			else:
				ncc.ctx.error("Unauthorized middle character in NAME.")

	#share whether we must continue parsing values or stop here (for the current instruction)
	return EOI






# ---------------- MAIN ENTRY POINT ----------------

#read body including nested instructions themselves (value parsing)
def Value__readWholeInstructionBody(ncc, body, inCall):

	#as long as nothing is stopping the algorithm
	while True:

		#read next useful character
		while True:
			if ncc.ctx.inc(): #no more value to read
				return
			c = ncc.ctx.get()

			#skip line feeds ONLY IF IN CALL
			if inCall and c == '\n':
				continue

			#indent or value separator => skip it
			if c != '\t' and c != ':':
				break

		#VALUE DETECTION FROM 1ST CHARACTER

		#case 1: end-of-instruction => end of value parsing
		if c == '\n':
			return

		#case 2: u1 detected
		elif c == '1':
			body.append(Value__parseU1(ncc))

		#case 3: u2 detected
		elif c == '2':
			body.append(Value__parseU2(ncc))

		#case 4: u4 detected
		elif c == '4':
			body.append(Value__parseU4(ncc))

		#case 5: u8 detected
		elif c == '8':
			body.append(Value__parseU8(ncc))

		#case 6: undefined size for literal value
		elif c in string.digits:
			Err__error("Cannot have literal value on given size " + c)

		#case 7: end of call => if inCall, our body is now full with its parameters
		elif c == ')':
			if not inCall:
				ncc.ctx.error("Can't have end-of-call outside a call.")
			return

		#case 8: subcontent
		elif c == '{':
			if inCall:
				ncc.ctx.error("Subcontents are not allowed in call parameters.")
			body.append(Value__parseSubcontent(ncc))

		#other (beginning-of-call is not allowed here, it must be preceeded by a NAME => only in Value__parseName)
		else:

			#name detected
			ordC = ord(c)
			if (ordC >= ord('a') and ordC <= ord('z')) or (ordC >= ord('A') and ordC <= ord('Z')) or c == '_':
				if Value__parseName(ncc, body, inCall): #true if received end-of-instruction OR end-of-call
					return
				# => in all cases, we stop our body parsing : body is full
				#no more value to stick to our instruction / no more value to read as call parameter

			#unauthorized beginning character
			else:
				ncc.ctx.error("Unauthorized beginning character in instruction value.")







