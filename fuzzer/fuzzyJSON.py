import json
import fuzzyUtils


#JSON Class
class Json:
    def defineKeys(self,data):
        keyArray = []
        for d in data:
            keyArray.append(d)
        return keyArray
    
    def __init__(self, data, executableFile, inputSize: int):
        self.data = json.loads(data)
        self.size = len(self.data)
        self.keyArray = self.defineKeys(self.data)
        self.executableFile = executableFile
        self.inputSize = fuzzyUtils.iterationFromSize(inputSize)

    #simialr to fuzzArrayType for iterativley chaning and testing data according to iteration.
    def assembler(self, testData, index):
        key = self.keyArray[index]
        data =  self.data[key]

        #if int
        if isinstance(data, int):
            for iteration in range (0,1000):
                testData[key] = iteration
                if fuzzyUtils.runPayload(json.dumps(testData), self.executableFile):
                    print("Successful Payload was found: ")
                    print(json.dumps(testData))
                    return True
            #if self.assembler(self.Data, index + 1):
                #return True

        #if list
        elif isinstance(data, list):
            pass

        #if string
        else:
            for iteration in self.inputSize:
                testData[key] = "A"*iteration
                if fuzzyUtils.runPayload(json.dumps(testData), self.executableFile):
                    return True

    def fuzzData(self):
        for index in range(0,self.size):
            if self.assembler(self.data, index):
                print("Error was found for file of JSON Type: " + self.executableFile + "\n")
                return True