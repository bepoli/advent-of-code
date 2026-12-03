#!/bin/bash

for ex in example*.txt; do
	exp_file=${ex%.*}.exp
	res=$(python3 solution.py "$ex")
	exp=$(cat $exp_file)
	if [ "$res" = "$exp" ]; then
		echo "PASS $ex $res $exp"
	else
		echo "FAIL $ex $res $exp"
	fi
done

