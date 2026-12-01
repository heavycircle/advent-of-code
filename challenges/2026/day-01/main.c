#include <stdio.h>
#include <stdlib.h>

#define MAX 1000

typedef struct node
{
    int item;
    int count;
    int first;
} entry;

static int compar(const void *a, const void *b)
{
    const entry *x = a, *y = b;
    return x->count != y->count ? y->count - x->count : x->first - y->first;
}

int main(void)
{
    static entry map[MAX];
    int n = 0;

    char line[64];
    while (fgets(line, sizeof(line), stdin) != NULL)
    {
        int val = (int)strtol(line, NULL, 10);
        if (val < 0 || val >= MAX)
            return fprintf(stderr, "out of range: %d\n", val), 1;

        entry *e = &map[val];
        if (e->count++ == 0)
            e->item = val, e->first = n++;
    }

    // Compact to the front
    n = 0;
    for (int v = 0; v < MAX; ++v)
        if (map[v].count)
            map[n++] = map[v];

    qsort(map, n, sizeof(*map), compar);

    printf("ONE: %d\n", map[0].item * map[1].item * map[2].item);
    printf("TWO: %d\n", map[n - 1].item * map[n - 2].item * map[n - 3].item);
    return 0;
}
