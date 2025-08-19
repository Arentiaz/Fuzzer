#!/usr/bin/env python3


import os
import re
import json
import math
import subprocess
import copy
import fuzzyUtils
import fuzzyCSV
import fuzzyJSON
from fuzzyUI import FuzzerUI
import time

#check if a file is a csv file.
def testCSV(data):
    filteredData = data.split("\n")[:-1]
    num = re.findall(",",filteredData[0])
    for d in filteredData:
        if num != re.findall(",",d):
            return False
    return True

#define the file type
def typeDef(data):
    if data[0] == "{":
        return "json"
    elif data[0] == "<":
        return "xml"
    elif testCSV(data):
        return "csv"
    else:
        return "plaintext"

#starting fuzzy function for the actual fuzzing.
def fuzzyer(binary_path, input_path, output_path, ui):
    executableFile = binary_path
    file = open(input_path,"r")
    try:
        data = file.read()
        fileType = typeDef(data)
    except:
        fileType = "binary"
    #print(fileType)
    inputSize = fuzzyUtils.getInputSize(executableFile)

    functions_found = 0
    breakpoints_reached = 0
    
    if ui:
        ui.update_stats(functions=functions_found, breakpoints=breakpoints_reached)

    match fileType:
        case "json":
            dataClass = fuzzyJSON.Json(data, executableFile, inputSize)
        case "csv":
            dataClass = fuzzyCSV.Csv(data, executableFile, inputSize)
        case "xml":
            pass
        case "plaintext":
            pass
        case "binary":
            pass
    
    dataClass.fuzzData()

def run_fuzzer():
    ui = FuzzerUI()

    binary_dir = "/binaries"
    binaries = [
        f for f in os.listdir(binary_dir) if os.path.isfile(os.path.join(binary_dir, f))
    ]

    # Initialize UI with list of files
    ui.initialize_files(binaries)
    ui.update_stats(total=len(binaries))
    ui.start()

    for binary_name in binaries:
        # Paths for binary, input, and output
        binary_path = os.path.join(binary_dir, binary_name)
        input_path = os.path.join("/example_inputs", f"{binary_name}.txt")
        output_path = os.path.join("/fuzzer_output", f"bad_{binary_name}.txt")
        
        # Create empty file for the output
        with open(output_path, "wb") as f:
            #put here function call to output data to output files
            pass
        
        try:
            if (
                os.path.exists(binary_path)
                and os.path.exists(input_path)
                and os.path.exists(output_path)
            ):
                ui.update_stats(current_file=binary_name)
                ui.start_file(binary_name)

                # Fuzzer logic
                fuzzer(binary_path, input_path, output_path, ui)

                ui.complete_file(binary_name, success=True)
                ui.update_stats(successful=ui.successful_fuzzes + 1)
        except Exception as e:
            print(f"Error fuzzing {binary_name}: {e}")
    
    ui.stop()

def printFileDirs(binary_path, input_path, output_path):
    print("binary paths:")
    print(binary_path)
    print("input paths:")
    print(input_path)
    print("output paths")
    print(output_path)

def fuzzer(binary_path, input_path, output_path, ui):
    fuzzyer(binary_path, input_path, output_path, ui)
    #printFileDirs(binary_path, input_path, output_path)

if __name__ == "__main__":
    run_fuzzer()

