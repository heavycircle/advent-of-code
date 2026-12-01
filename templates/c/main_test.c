#include <string.h>
#include <utest.h>

// main.c with its main() renamed, so that UTEST_MAIN() below is this
// program's: the tests can call main.c's functions, static ones too.
#define main solution_main
#include "main.c"
#undef main

// Inputs live next to this file; __FILE__ finds them wherever the tests run from.
static long run(long (*part)(FILE *), const char *name)
{
    char path[4096];
    const char *slash = strrchr(__FILE__, '/');
    if (slash)
        snprintf(path, sizeof path, "%.*s/%s", (int)(slash - __FILE__), __FILE__, name);
    else
        snprintf(path, sizeof path, "%s", name);

    FILE *fp = fopen(path, "r");
    if (!fp)
    {
        perror(path);
        return -1;
    }
    long result = part(fp);
    fclose(fp);
    return result;
}

UTEST(part1, example)
{
    EXPECT_EQ(0, run(part1, "test.txt"));
}

UTEST(part2, example)
{
    EXPECT_EQ(0, run(part2, "test.txt"));
}

UTEST_MAIN()
