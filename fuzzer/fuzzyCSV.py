import fuzzyUtils
import re
import copy

#creates a 2D array from the CSV text file
def filterCsv(data):
    filteredData = data.split("\n")[:-1]
    rows = len(filteredData)
    columns = len(re.findall(",",filteredData[0]))
    dataArray = []
    for d in filteredData:
        dataArray.append(d.split(","))
    return rows, columns, dataArray

#CSV calss
class Csv: #currently works for csv1 and csv2
    def __init__(self, data, executableFile, inputSize: int):
        self.rows, self.columns ,self.dataArray = filterCsv(data)
        self.numCells = self.rows * self.columns
        self.data = data
        self.executableFile = executableFile
        if inputSize > 0:
            self.inputSize = fuzzyUtils.iterationFromSize(inputSize)[:50]
        else:
            self.inputSize = fuzzyUtils.iterationFromSize(inputSize)
        #print(self.dataArray); print(self.rows); print(self.columns); print(self.numCells); print(self.data)

    def fuzzData(self):
        tempData = copy.deepcopy(self.dataArray)
        counter = 0
        rowCounter = self.rows

        for i in range(0,20):
            while counter < rowCounter:
                if fuzzyUtils.fuzzArrayType(counter, tempData, self.dataArray, self.columns, self.inputSize, self.executableFile, self.rows):
                    print("Error was found for file of CSV type: " + self.executableFile + "\n")
                    return True
                counter += 1

            tempData += self.dataArray
            rowCounter += self.rows