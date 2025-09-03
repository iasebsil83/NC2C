#<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< nc/hex.py

# ---------------- HEX READ & CONVERT ----------------

#half-byte
def chr__fromHexToUByt(c):
	c    = ord(c)
	ord0 = ord('0')
	ord9 = ord('9')
	orda = ord('a')
	ordf = ord('f')
	if c >= ord0 and c <= ord9:
		return c - ord0
	if c >= orda and c <= ordf:
		return c - orda + 0x0a
	return 0xff

#u1
def str__hex_toU1(input):
	if len(input) < 2:
		print("String \"" + input + "\" too short to be converted into u1 (at least 2 characters required).")
	pow1 = chr__fromHexToUByt(input[0])
	pow0 = chr__fromHexToUByt(input[1])
	return u1(pow1 << 4 | pow0)

def str__hex_toU2(input):
	if len(input) < 4:
		print("String \"" + input + "\" too short to be converted into u2 (at least 4 characters required).")
	pow3 = chr__fromHexToUByt(input[0])
	pow2 = chr__fromHexToUByt(input[1])
	pow1 = chr__fromHexToUByt(input[2])
	pow0 = chr__fromHexToUByt(input[3])
	return u2(
		pow3 << 12 | pow2 << 8 | \
		pow1 <<  4 | pow0
	)

def str__hex_toU4(input):
	if len(input) < 8:
		print("String \"" + input + "\" too short to be converted into u4 (at least 8 characters required).")
	pow7 = chr__fromHexToUByt(input[0])
	pow6 = chr__fromHexToUByt(input[1])
	pow5 = chr__fromHexToUByt(input[2])
	pow4 = chr__fromHexToUByt(input[3])
	pow3 = chr__fromHexToUByt(input[4])
	pow2 = chr__fromHexToUByt(input[5])
	pow1 = chr__fromHexToUByt(input[6])
	pow0 = chr__fromHexToUByt(input[7])
	return u4(
		pow7 << 28 | pow6 << 24 | \
		pow5 << 20 | pow4 << 16 | \
		pow3 << 12 | pow2 <<  8 | \
		pow1 <<  4 | pow0
	)

def str__hex_toU8(input):
	if len(input) < 16:
		print("String \"" + input + "\" too short to be converted into u8 (at least 16 characters are required).")
	powF = chr__fromHexToUByt(input[ 0])
	powE = chr__fromHexToUByt(input[ 1])
	powD = chr__fromHexToUByt(input[ 2])
	powC = chr__fromHexToUByt(input[ 3])
	powB = chr__fromHexToUByt(input[ 4])
	powA = chr__fromHexToUByt(input[ 5])
	pow9 = chr__fromHexToUByt(input[ 6])
	pow8 = chr__fromHexToUByt(input[ 7])
	pow7 = chr__fromHexToUByt(input[ 8])
	pow6 = chr__fromHexToUByt(input[ 9])
	pow5 = chr__fromHexToUByt(input[10])
	pow4 = chr__fromHexToUByt(input[11])
	pow3 = chr__fromHexToUByt(input[12])
	pow2 = chr__fromHexToUByt(input[13])
	pow1 = chr__fromHexToUByt(input[14])
	pow0 = chr__fromHexToUByt(input[15])
	return u8(
		powF << 60 | powE << 56 | \
		powD << 52 | powC << 48 | \
		powB << 44 | powA << 40 | \
		pow9 << 36 | pow8 << 32 | \
		pow7 << 28 | pow6 << 24 | \
		pow5 << 20 | pow4 << 16 | \
		pow3 << 12 | pow2 <<  8 | \
		pow1 <<  4 | pow0
	)







