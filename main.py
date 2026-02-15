# imports
import re
import os
import sys

def logs(file):
	# Reading the file and making it into a list
	with open(file) as f:
		content = f.readlines()

	# creating the variables I need
	logs = []
	error_count = 0
	info_count = 0
	warn_count = 0

	# Striping newlines from machine
	for i in content:
		logs.append(i.strip())

	# Iterating through logs and counting the different types of logs
	for i in logs:
		if "error".upper() in i:
			error_count += 1
		elif "info".upper() in i:
			info_count += 1
		elif "warn".upper() in i:
			warn_count += 1
		else:
			pass
	# printing the results
	print("Total logs:", str(error_count + info_count + warn_count))
	print("-" * 14)
	print("Error Logs:", error_count)
	print("Info Logs:", info_count)
	print("Warn Logs:", warn_count)
	print()

	# Grabbing the ips
	ip_pat = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
	ips = []
	for i in logs:
		gotem = ip_pat.findall(i)
		ips.extend(gotem)
	unique_ips = list(set(ips))

	# printing out results
	print("The unique IPS:")
	print("-"*15)

	for i in unique_ips:
		print(i)
	print()


	# Grabbing the first and last log
	print("The first and last log of file:")
	first_log = logs[0]
	first_log_li = first_log.split(" ")
	print("First Log:", first_log_li[0])
	last_log = logs[-1]
	last_log_li = last_log.split(" ")
	print("Last Log:", last_log_li[0])



while True:
	file = input("Please enter a file: ")
	if os.path.isfile(file):
		logs(file)
		sys.exit()
	else:
		print("Please enter a real File!!!")
		print()
