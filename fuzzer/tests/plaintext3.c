#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    printf("I was just trying to be friendly :(\n");
    system("/bin/sh");
}

void get_name() {
    char name[16];
    
    printf("What's your name? ");
    fgets(name, 1024, stdin); // VULN: using big size
    
    printf("Hello, %s!\n", name);
}

int main() {
    get_name();
    return 0;
}