import subprocess
import copy
import random

#actually uses the payload to run the executable
def runPayload(payload, executableFile):
    process = subprocess.run([executableFile],input = payload, capture_output = True, text = True)
    #print(process.stdout)
    if process.returncode != 0:
        return True
    return  False

#remove useless characters from the assembly part of the code to get the size
def sanitiseAssembly(stdout):
    setSize = (stdout[:-1]).split(",")
    size = int(setSize[0][1:],16)
    return(size)

def getInputSize(executableFile):
    #objdump -d ./binaries/executable | grep -B 2 "call.*get" | grep 0x   absolute gaming
    #for some reason get becomes <_init+0x170> and fread becomes <_init+0x100> when using a dockerfile
    readCommands = ["<_init+0x170>", "<_init+0x100>", "get", "fread"]
    for c in readCommands:
        #'objdump -d .' + executableFile + '|grep -B 2 "call.*' + c +'"| grep "esi" | rev | cut -d " " -f 1 | rev'
        command = 'objdump -d .' + executableFile + '|grep -B 2 "call.*' + c +'"| grep "esi" | rev | cut -d " " -f 1 | rev'
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # Capture the output and errors
        stdout, stderr = process.communicate()
    # Decode and print the output
        if stderr:
            print(f"Error: {stderr.decode()}")
            return -1
        if stdout:
            return sanitiseAssembly(stdout.decode())
        else:
            return 0
        
#creates the array storing iteration numbers to go through
def iterationFromSize(inputSize):
    if inputSize <= 0:
        return range(0,1000)
    else:
        return list(reversed(range(inputSize + 1)))
    
#creates a new array, and iterativley changes the internal data, according to the array of iterations
def fuzzArrayType(rowNumber, data, originalData, numOfColumns, inputSize, executableFile, rowSize):
    tempData = copy.deepcopy(data)
    for i in range(0,numOfColumns + 1):
        for j in inputSize:
            tempData[rowNumber][i] = "A"*j
            if runPayload(assembleArray(tempData), executableFile):
                print("Successful Payload was Found:\n")
                print(assembleArray(tempData))
                return True
        tempData[rowNumber][i] = originalData[rowNumber % rowSize][i]

#reassembles the csv from the 2D array
def assembleArray(data):
    payload = ""
    for d in data:
        for j in d:
            payload += j +','
        payload = payload[:-1] + '\n'
    return payload[:-1]

# function to replace an integer with a random value, either
# bitflipped, zero, 1, negative, INT_MAX, etc.
# returns an array of things to try
def fuzzInteger(integer):
    return [
        0, 
        1, 
        -1, 
        ~integer, 
        integer + random.randint(0,6000), 
        integer - random.randint(0,6000),
        2**32, # maximum 32-bit integer
        -2**32,
        2**64, # maximum 64-bit integer
        -2**64
    ]

# function to replace a string with a random value, either
# very long (attempting overflow), adding special characters, or empty string
# returns an array of things to try
def fuzzString(string):
    return [
        "",
        "\0",
        string * 500000,
        string + "\0" + string,
        string + "\n" + string,
        string + "\t" + string,
        string + "\\" + string,
        string + "\0" * 10,
        string[::-1]
    ]
