#!/bin/bash

source /ai/runtimes/python-envs/llm/bin/activate

cd /ai/projects/ai/local-llm-lab

export PYTHONPATH=$(pwd)

python src/main.py