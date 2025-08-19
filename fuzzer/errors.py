#!/usr/bin/env python3

MINOR_PROBLEM = 1
MAJOR_PROBLEM = 2
OUT_OF_MEMORY = 125
COMMAND_CANNOT_EXECUTE = 126
COMMAND_NOT_FOUND = 127
SIGILL = 132
SIGTRAP = 133
SIGABRT = 134
SIGFPE = 137
HIGH_MEMORY_USAGE = 137
SIGBUS = 138
SEGMENTATION_FAULT = 139
SIGXCPU = [152, 158]
SIGXFSZ = [153, 159]


def printError(int errorCode):
    match errorCode:
        case MINOR_PROBLEM:
            print("Abnormal termination due to a minor problem in the code.")
        case MAJOR_PROBLEM:
            print("Abnormal termination due to a major problem in the code.")
        case OUT_OF_MEMORY:
            print("Program is out of memory.")
        case COMMAND_CANNOT_EXECUTE:
            print("Command cannot be executed.")
        case COMMAND_NOT_FOUND:
            print("Command not found.")
        case SIGILL:
            print("SIGILL: program aborted due to illegal instruction or binary corruption.")
        case SIGTRAP:
            print("SIGTRAP: program aborted due to illegal division by zero.")
        case SIGABRT:
            print("SIGABRT: program aborted due to failed assertion.")
        case SIGFPE:
            print("SIGFPE: program aborted due to floating point exception or integer overflow.")
        case HIGH_MEMORY_USAGE:
            print("High memory usage: program used too much memory.")
        case SIGBUS:
            print("SIGBUS: program aborted due to unaligned memory access.")
        case SEGMENTATION_FAULT:
            print("Segmentation fault: program was trying to access a memory location not allocated to it.")
        case x if x in SIGXCPU :
            print("SIGXCPU: program aborted because CPU time limit was exceeded.")
        case x if x in SIGXFSZ:
            print("SIGXFSZ: program aborted because file size limit was exceeded.")
        case _:
            print("Error unknown.")