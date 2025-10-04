#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdbool.h>

int main(int argc, char *argv[])
{
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }
    // Open the memory card
    FILE *card = fopen(argv[1], "r");
    if (card == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    uint8_t buffer[512];
    FILE *img = NULL;
    // While there's still data left to read from the memory card
    int file_counter = 0;
    char filename[8];
    bool first_jpeg = false;
    while (fread(buffer, 1, 512, card) == 512)
    {
        // Create JPEGs from the data
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
        {
            if (first_jpeg == false)
            {
              sprintf(filename, "%03i.jpg", file_counter);
              img = fopen(filename, "w");
              first_jpeg = true;
            }
            else
            {
                fclose(img);
                sprintf(filename, "%03i.jpg", file_counter);
                img = fopen(filename, "w");
            }
            file_counter++;
        }
        if (first_jpeg == true)
        {
            fwrite(buffer, 1, 512, img);
        }
    }
    if (img != NULL)
    {
        fclose(img);
    }
    fclose(card);
}
