#include <stdio.h>
#include <string.h>

static const char *const bad_strings[] = { "ab", "cd", "pq", "xy" };

#define LEN(arr) (sizeof(arr) / sizeof((arr)[0]))

static int is_nice_one(const char *str)
{
    // Check 1: 3 vowels
    int vow = 0;
    for (const char *p = str; *p; ++p)
        vow += strchr("aeiou", *p) != NULL;
    if (vow < 3)
        return 0;

    // Check 2: double-letter
    int dl = 0;
    for (int i = 0; str[i + 1] != '\0'; ++i)
    {
        if (str[i] == str[i + 1])
        {
            dl = 1;
            break;
        }
    }
    if (!dl)
        return 0;

    // Check 3: bad strings
    for (size_t i = 0; i < LEN(bad_strings); ++i)
    {
        if (strstr(str, bad_strings[i]))
            return 0;
    }

    return 1;
}

static int is_nice_two(const char *str)
{
    // Check 1: pairs
    int pair = 0;
    for (int i = 0; str[i + 2] != '\0'; ++i)
    {
        char tmp[3] = { str[i], str[i + 1] };
        if (strstr(&str[i + 2], tmp))
        {
            pair = 1;
            break;
        }
    }
    if (!pair)
        return 0;

    // Check 2: sandwich-letter
    int dl = 0;
    for (int i = 0; str[i + 2] != '\0'; ++i)
    {
        if (str[i] == str[i + 2])
        {
            dl = 1;
            break;
        }
    }
    if (!dl)
        return 0;

    return 1;
}

int main(void)
{
    char line[20];
    int one = 0, two = 0;

    while (fgets(line, sizeof(line) - 1, stdin) != NULL)
    {
        one += is_nice_one(line);
        two += is_nice_two(line);
    }

    printf("ONE: %d\n", one);
    printf("TWO: %d\n", two);
    return 0;
}
