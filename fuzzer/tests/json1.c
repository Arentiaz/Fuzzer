#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    system("/bin/sh");
}

int main() {
    char buffer[64];
    char json[1024];
    
    fgets(json, sizeof(json), stdin);
    
    // VULN: copies without size check if input is like {"data": "AAAAAA..."}
    if(strstr(json, "\"data\": \"")) {
        strcpy(buffer, strstr(json, "\"data\": \"") + 9);
    }
    
    printf("Read: %s\n", buffer);
    return 0;
}