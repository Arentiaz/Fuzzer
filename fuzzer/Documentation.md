Fuzzer Documentation:
General Fuzzer:
Plaintext 1 	complete
Plaintext 2 	complete
Plaintext 3 	complete
CSV1 		complete
CSV2 		complete
JSON1 	complete
JSON2 	complete
XML1 		fuzzing added
XML2 		fuzzing added
XML3		complete
JPG1 		fuzzing added
ELF 		NONE
PDF 		NONE	


Fuzzer functionality
Fuzzer:
The start of the execution.
Run_fuzzer()
Extracts and stores file names from files within the binary and example_inputs folder.
Initiates the UI with the file names and starting statistics

Fuzzyer()
Checkers the type of file from the input and calls the subsequent classes:
<> will define XML
{} will define JSON
Cells with separators and equal columns will define csv
If the file can't be read normally, will be binary.
Otherwise plaintext.

Calls utils input analyser getInputSize() for the size limit of the input.
Anything more than the input size is useless will get removed
Anything less than the input size will probably not do anything
		

Utils:
Utility function used by the fuzzing classes:
runPayload()
Given a payload (modified data), we send it to the target file
Need to distinguish between binary and regular text for subprocces
Captures the return code to identify a crash.

	sanitiseAssembly(), getInputSize()
		These two work in conjunction to extract binary code using objdump
		Extract the calls for user inputs defined by <_init> calls.
		Returns this back to fuzzy
	
	IterationFromSize()
		Gives an array of numbers depending on if an input size was identified.
		If input size was identified, give an array of descending indexes from maxsize
		Otherwise, just give a big array of ascending indexes.
	
	fuzzArrayType() and fuzzBinaryArray
		When given an array, split into cells and find if there are any bytes.
		If there are then it will proceed to give a keys to those corresponding bytes
It will then loop through the keys, modifying each byte into a different random byte.
		Then it will reconstruct the array and send that to the payload runner.


	assembleArray()
		Combine the segmented data used in arrays using different separators

	getBinaryKeys()
		Loops through the individual indexes of a byte-containing array.
		Finds indexes of arrays that contain a byte and returns it

	fuzzInteger()
		Gives a bunch of large random numbers, of a given size that may crash some programs, given in array form

	fuzzString()
		Gives a bunch of strings, that may crash some programs, given in array form


	
Plaintext:
fuzBinary()
		Will call the getBinaryKeys() from utils to obtain the indexes of bytes
		Modify the bytes with random bytes

fuzzData()
		Identifies the format of each character as a string, int or binary
		Fuzzes accordingly to the format of a given character
		Uses given arrays from fuzzInteger and fuzzString as character inputs.

CSV
	fuzzData()
		Creates 2 types of fuzzing, one binary, one normal input
		Each iteration within fuzzData, concatenates example input on top of itself
		Each iteration, separates the example input into a 2D array.
		Loops through each cell, changing the data within the cell, according to the data format (str, int or binary)

XML Initialization and Parsing

Data Loading: The XML fuzzer takes an XML data string, parses it using xml.etree.ElementTree, and 
creates an internal representation of the XML structure. It is also converted into string to ease the process of mutation.

Executable Configuration: The fuzzer will run the payload through the executableFile with each mutated XML input.

Input Size Configuration: The fuzzer uses an inputSize parameter to define the number 
of mutation iterations, based on a helper function from fuzzyUtils.

Mutation Selection: The fuzzer employs three primary mutation functions—mutateTag, mutateAttribute, and 
mutateText—and randomly selects one for each iteration.

Payload Execution: For each mutated XML payload, the fuzzer executes the specified program with the mutated 
input and captures any unusual behaviour. It logs output details if the executable produces non-zero return codes, signalling a crash.

Error Logging and Output

Error Capture: The fuzzer captures and displays the return code, standard output, and 
standard error for any test case that causes a crash or error.

Payload Logging: For any payload that causes unexpected behaviour, the fuzzer logs the successful mutation.

JSON
	fuzInt()
		If an integer is identified within the JSON, this is called,
		Changes the integer data within a key to differing numbers
	
	fuzStr()
		Similar to fuzInt

	assembler()
		Identifies if a key has data stored as hex byte, list, int or str
		Hex actually cant be stored in a JSON file lol.
		Calls the relevant fuzInt or fuzStr()
		If the data inside is actually an array, we treat it like a CSV array, again identifying the input type and modifying accordingly.

	keyOverlfow()
		Make the json input into a dictionary,
		Add a significant number of new keys into the dictionary

JPG (fuzzyBinary file)
Did not manage to fuzz the file, but was still interesting.
	Magic bytes for a JPEG is \xff\xD8, anything else we didn't program for.

malform_huffman_table(image_data):
		Identifies start of huffman table from \xff\xc4
		size determined by start of each table
		Can change how the jpeg data is decoded

       	malform_quantization_table(image_data):
		Identifies start of quantization table from \xff\xdb
		Is of size 64, as such we randomly modify each of these 64 bytes
		Can change how the jpeg is compressed

        	corrupt_app0(image_data):
		Specifies the data format for the jpeg, identified as \xff\xe0
		Changes the marker to a random 

        	swap_bytes(image_data):
		Split bytes by newline characters,
		Will rearranger segments randomly and return to subprocess for execution

        	elif self.basic_Modifications(input_file):
		Modifies the jpeg resolution
		Modifies the metadata of the jpeg
		



Harness Functionality
Crash type is detected, 1’s are avoided, intended by program
Crash is of type -6 and -11.
-6 is abort
-11 is segfault
For coverage, we have found all the jumps, however we are unable to do breakpoints and actually calculate the % coverage.

For logging, you will need to extend the terminal to see all the necessary data.
When the program has completed, all outputs are printed above the terminal UI.
Something awesome
OBJ dumps is used to find important parts of machine code.
Mainly the sizes of inputs, which will allow the program to run much more smoothly and faster, removing unnecessary sizes.
Similarly, we use magic bytes for binary files to find what type of file we are actually reading.
