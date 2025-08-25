#!/usr/bin/env python3
import sys

for line in sys.stdin:
	parts = line.strip().split(",")
	
	#Skip malformed rows
	if len(parts) < 9:
		continue

	origin = parts[8].strip().upper()
	dest = parts[6].strip().upper()

	#Skip header row and invalid codes
	if origin == "ORIGIN" or dest == "DESTINATION":
		continue
	if len(origin) != 3 or len(dest) != 3:
		continue

	#Emit route
	print(f"{origin}-{dest}\t1")

