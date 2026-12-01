#!/usr/bin/env bash

# Requires bc: sudo apt/dnf install bc

sort real.txt | uniq -c | sort -nr | head -3 | awk '{print $2}' | paste -s -d '*' | bc
sort real.txt | uniq -c | sort -nr | tail -3 | awk '{print $2}' | paste -s -d '*' | bc
