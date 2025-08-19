#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    system("/bin/sh");
}

int main() {
    char json[1024];
    char message[256];
    
    fgets(json, sizeof(json), stdin);
    
    if(strstr(json, "\"msg\": \"")) {
        strcpy(message, strstr(json, "\"msg\": \"") + 8);
        printf(message);  // VULN: format strings
    }
    
    return 0;
}