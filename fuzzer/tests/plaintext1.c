#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BUFFER_SIZE 64

void win() {
    printf("PWNED!");
    system("/bin/sh");
}

void vuln(char* input) {
    char buffer[BUFFER_SIZE];
    printf("Input: %s\n", input);
    strcpy(buffer, input); // VULN: no bounds checking copy into a smaller buffer
    printf("Buffer: %s\n", buffer);
}

int main() {
    char input[1024];
    printf("To pwn or not to pwn: ");
    if (fgets(input, sizeof(input), stdin) != NULL) {
        input[strcspn(input, "\n")] = 0;
        vuln(input);
    }
    
    printf("Program completed successfully!\n");
    return 0;
}
