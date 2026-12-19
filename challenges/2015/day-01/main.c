#include <stdio.h>

int main(void)
{
    int one = 0, chr = 0, count = 1, printed = 0;
    while ((chr = getchar()) != EOF)
    {
        // Part Two
        if (one == 0 && chr == ')' && !printed)
        {
            printf("TWO: %d\n", count);
            printed = 1;
        }

        // Part One
        if (chr == '(')
            ++one;
        else if (chr == ')')
            --one;

        ++count;
    }

    printf("ONE: %d\n", one);

    return 0;
}
