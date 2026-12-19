#include <stdio.h>
#include <string.h>

#define N 8192
#define W (2 * N + 1)
static unsigned char seen[W * W];

typedef struct Point
{
    int x;
    int y;
} Point;

static int move(Point *p, int chr)
{
    switch (chr)
    {
    case '^':
        ++p->y;
        return 1;
    case 'v':
        --p->y;
        return 1;
    case '>':
        ++p->x;
        return 1;
    case '<':
        --p->x;
        return 1;
    default:
        return 0;
    }
}

// Use bitwise arithmetic to avoid having to reset the board.
static int insert(Point p, unsigned char bit)
{
    unsigned char *c = &seen[(p.y + N) * W + (p.x + N)];
    if (*c & bit)
        return 0;

    *c |= bit;
    return 1;
}

int main(void)
{
    int chr, turn = 0;
    Point santa = { 0, 0 }, pair[2] = { { 0, 0 }, { 0, 0 } };
    int one = insert(santa, 1), two = insert(santa, 2);

    while ((chr = getchar()) != EOF)
    {
        move(&santa, chr);
        move(&pair[turn], chr);

        one += insert(santa, 1);
        two += insert(pair[turn], 2);
        turn ^= 1;
    }

    printf("ONE: %d\n", one);
    printf("TWO: %d\n", two);
    return 0;
}
