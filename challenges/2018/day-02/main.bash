#!/usr/bin/env bash

part-one() {
    local twos=0 threes=0
    # Read the lines
    for line in "${LINES[@]}"; do
        # Make the hashmap
        local -A counts=()
        for ((i = 0; i < "${#line}"; ++i)); do
            chr="${line:i:1}"
            ((counts[$chr]++))
        done

        # Check the counts
        local two=0 three=0
        for key in "${!counts[@]}"; do
            ((two == 0 && counts["$key"] == 2)) && two=1
            ((three == 0 && counts["$key"] == 3)) && three=1
        done

        # Aggregate counts
        ((twos += two))
        ((threes += three))
    done

    echo "ONE: $((twos * threes))"
}

part-two() {
    # Compare each pair of IDs once
    for ((i = 0; i < ${#LINES[@]}; ++i)); do
        local std="${LINES[i]}"

        for ((j = i + 1; j < ${#LINES[@]}; ++j)); do
            local chk="${LINES[j]}"

            # Check for off by one
            local good=1 flag=-1
            for ((k = 0; k < "${#std}"; ++k)); do
                [[ "${std:k:1}" == "${chk:k:1}" ]] && continue

                if ((flag != -1)); then
                    good=0
                    break
                else
                    flag="$k"
                fi
            done

            # Found an off by one
            ((good == 1)) || continue
            echo "TWO: ${std:0:flag}${std:flag+1}"
            return 0
        done
    done
}

main() {
    declare -ga LINES
    mapfile -t LINES

    part-one
    part-two
}

main "$@"
