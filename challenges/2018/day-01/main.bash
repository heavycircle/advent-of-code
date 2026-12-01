#!/usr/bin/env bash

part-one() {
    local sum=0
    for line in "${LINES[@]}"; do
        ((sum += line))
    done

    echo "ONE: $sum"
}

part-two() {
    local sum=0
    local -A seen

    while true; do
        for line in "${LINES[@]}"; do
            ((sum += line))

            # Check if we've been here before
            if [[ -n ${seen[$sum]+x} ]]; then
                echo "TWO: $sum"
                return 0
            fi

            # Add to the list
            seen[$sum]=1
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
