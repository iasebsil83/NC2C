#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< std/io.py

# ---------------- IO ----------------

#read/write file
def IO__readFile(path):
	f = open(path, "r")
	s = f.read()
	f.close()
	return s

def IO__writeFile(path, text):
	f = open(path, "w")
	f.write(text)
	f.close()













