#include <cs50.h>
#include <stdio.h>

void print_spaces(int spaces);

void print_bricks(int bricks);

int main(void)
{

    int height;

    do
    {
        height = get_int("Height: ");
    } while (height > 8 || height < 1);

    for (int i = 0; i < height; i++)
    {
        print_spaces(height - i - 1);
        print_bricks(i + 1);
        printf("  ");
        print_bricks(i + 1);
        printf("\n");
    }
    return 0;
}

void print_spaces(int spaces)
{
    for (int i = 0; i < spaces; i++)
    {
        printf(" ");
    }
}

void print_bricks(int bricks)
{
    for (int i = 0; i < bricks; i++)
    {
        printf("#");
    }
}

