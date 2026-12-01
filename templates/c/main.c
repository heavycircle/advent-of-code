#include <stdio.h>
#include <stdlib.h>

static long part1(FILE *fp)
{
    long result = 0;
    char *line = NULL;
    size_t cap = 0;
    while (getline(&line, &cap, fp) != -1)
    {
    }
    free(line);
    return result;
}

static long part2(FILE *fp)
{
    long result = 0;
    char *line = NULL;
    size_t cap = 0;
    while (getline(&line, &cap, fp) != -1)
    {
    }
    free(line);
    return result;
}

int main(void)
{
    printf("ONE: %ld\n", part1(stdin));

    if (fseek(stdin, 0, SEEK_SET) != 0)
    {
        perror("rewind stdin (use `./main < file`, not a pipe)");
        return EXIT_FAILURE;
    }

    printf("TWO: %ld\n", part2(stdin));
    return EXIT_SUCCESS;
}
