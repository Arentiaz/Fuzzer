#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int secret_value = 0;

void win() {
    printf("You found the secret value!\n");
    system("/bin/sh");
}

int main() {
    char input[100];
    printf("=== Secret Value Checker ===\n");
    printf("Try to set the secret value to 0x1337!\n");
    printf("Enter your magic spell: ");
    fgets(input, sizeof(input), stdin);
    printf("Casting spell: ");
    printf(input);  // VULN: format string
    
    if (secret_value == 0x1337) {
        win();
    } else {
        printf("Secret value is: %x\n", secret_value);
        printf("Not quite magical enough...\n");
    }
    return 0;
}
