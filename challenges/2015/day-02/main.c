#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define AREA(l, w)      (l * w)
#define PERIM(l, w)     (2 * (l + w))
#define VOLUME(l, w, h) (l * w * h)

static long min_area(long l, long w, long h)
{
    long min = AREA(l, w);
    if (AREA(l, h) < min)
        min = AREA(l, h);
    if (AREA(w, h) < min)
        min = AREA(w, h);
    return min;
}

static long min_perim(long l, long w, long h)
{
    long min = PERIM(l, w);
    if (PERIM(l, h) < min)
        min = PERIM(l, h);
    if (PERIM(w, h) < min)
        min = PERIM(w, h);
    return min;
}

static long surface_area(long l, long w, long h)
{
    return 2 * (l * w + l * h + w * h);
}

int main(void)
{
    char line[16] = { 0 };

    long one = 0, two = 0;
    while (fgets(line, sizeof(line) - 1, stdin) != NULL)
    {
        long l = strtol(strtok(line, "x"), NULL, 10);
        long w = strtol(strtok(NULL, "x"), NULL, 10);
        long h = strtol(strtok(NULL, "x"), NULL, 10);

        one += (surface_area(l, w, h) + min_area(l, w, h));
        two += (VOLUME(l, w, h) + min_perim(l, w, h));
    }

    printf("ONE: %ld\n", one);
    printf("TWO: %ld\n", two);

    return 0;
}
