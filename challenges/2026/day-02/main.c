#include <stdio.h>

static const char rank[256] = { ['r'] = 0, ['o'] = 1, ['y'] = 2, ['g'] = 3, ['b'] = 4, ['v'] = 5 };
#define N 6

static inline int distance(int a, int b)
{
    return (rank[b] - rank[a] - 1 + N) % N + 1;
}

int main(void)
{
    unsigned int one = 0;
    unsigned int two = 0;
    int counts[N] = { 0 };

    int left = 'r';
    int right = left;
    unsigned int len = 0;
    while ((right = getchar()) != EOF && right != '\n')
    {
        // Prep for Part 2
        counts[rank[right]]++;

        one += distance(left, right);
        left = right;
        ++len;
    }
    printf("ONE: %u\n", one);

    int last = -1; // Ignoring error checking, we'll find something.
    for (int i = 1; i < N; ++i)
    {
        if (counts[i] > 0)
        {
            last = i;
            break;
        }
    }

    two = (N * len) - (N - last);
    printf("TWO: %u\n", two);

    return 0;
}
