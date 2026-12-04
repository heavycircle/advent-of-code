#include <stdio.h>
#include <stdlib.h>

typedef struct point
{
    int x;
    int y;
} Point;

static int in(Point *lst, unsigned int len, Point p)
{
    for (unsigned int i = 0; i < len; ++i)
    {
        if (p.x == lst[i].x && p.y == lst[i].y)
            return 1;
    }
    return 0;
}

int main(void)
{
    Point *points = NULL;

    int chr, x = 0, y = 0, n = 0;
    while ((chr = getchar()) != EOF)
    {
        if (chr == '\n')
        {
            x = 0, ++y;
            continue;
        }

        if (chr == '#')
        {
            points = realloc(points, (n + 1) * sizeof(Point));
            points[n++] = (Point) { x, y };
        }

        ++x;
    }

    unsigned int one = 0, two = 0;
    for (int i = 0; i < n; ++i)
    {
        for (int j = i + 1; j < n; ++j)
        {
            Point pi = points[i], pj = points[j];

            // One: Start with topline, make squares.
            Point ols = (Point) { pi.x, pi.y + pj.x - pi.x };
            Point ors = (Point) { pj.x, pj.y + pj.x - pi.x };
            if (pi.y == pj.y && in(points, n, ols) && in(points, n, ors))
                ++one;

            // Two: Start with two points, draw connectors. Double counts.
            Point tls = (Point) { pi.x - pj.y + pi.y, pi.y + pj.x - pi.x };
            Point trs = (Point) { pj.x - pj.y + pi.y, pj.y + pj.x - pi.x };
            if (in(points, n, tls) && in(points, n, trs))
                ++two;
        }
    }

    printf("ONE: %u\n", one);
    printf("TWO: %u\n", two / 2);

    if (points)
        free(points);
    return 0;
}
