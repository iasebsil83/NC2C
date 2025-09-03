# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< main.py

# ---------------- TOOLS ----------------

#help menu
def printUsage():
	print("Usage: chibincc [options] <nc_file>");
	print("\nCompile NC source code into object format.\n");
	print("  -h, --help : Show this help menu.")
	exit()






# ---------------- EXECUTION ----------------

#main
def main(args):

	#no argument
	if len(args) < 2:
		Err__error("Missing input file as 1st argument.")

	#help option
	if args[1] in ("-h", "--help"):
		printUsage()
		return Err__SUCCESS

	#undefined option
	if args[1].startswith("-"):
		Err__error("Undefined option '" + args[1] + "'.")

	#parse & run NC program
	inputPath = args[1]
	ncc = NC__parse( Parsing_ctx(inputPath, IO__readFile(inputPath)) )
	print(repr(ncc)) #ncc.toC()

	#terminated successfully
	return Err__SUCCESS

#run
exit(main(sys.argv))
