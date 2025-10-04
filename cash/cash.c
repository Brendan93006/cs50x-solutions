#include <cs50.h>
#include <stdio.h>

int main(void)
{

    int change;

    do
    {
        change = get_int("Change owed: ");
    } while (change < 0);
    int quarter = 25;
    int dime = 10;
    int nickel = 5;
    int penny = 1;
    int coins = 0;

    while (change >= quarter)
    {
        change -= quarter;
        coins++;
    }
    while (change >= dime)
    {
        change -= dime;
        coins++;
    }
    while (change >= nickel)
    {
        change -= nickel;
        coins++;
    }
    while (change >= penny)
    {
        change -= penny;
        coins++;
    }
    printf("%d\n", coins);
    return 0;
}
