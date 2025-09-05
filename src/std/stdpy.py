# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< std/stdpy.py

# -------- IMPORTATIONS --------

#system
import string, os, sys, subprocess






# -------- PATHS --------

#current execution directory
CXD = os.path.dirname(os.path.realpath(sys.argv[0]))






# -------- TOOLS --------

#exact sub
def exactSub(iterable, start, stop):
	return iterable[start:stop+1]

#str
def str__expandTabs(s, expansionLength):
	resultLen     = len(s) + (expansionLength-1) * s.count('\t')
	result        = ""
	for index in range(len(s)):
		c = s[index]
		if c == '\t':
			for d in range(expansionLength):
				result += ' '
		else:
			result += c
	return result

#name
def Path__name(filename):
	return '.'.join(filename.split('.')[:-1])

#errors
Err__SUCCESS = 0
Err__FAILURE = 1
def Err__error(msg, err=Err__FAILURE):
	print("[ ERROR ] " + msg)
	exit(err)








