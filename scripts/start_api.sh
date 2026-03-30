#!/bin/bash

source /ai/runtimes/python-envs/llm/bin/activate
cd /ai/projects/ai/local-llm-lab
export PYTHONPATH=$(pwd)

uvicorn src.service.app:app --host 0.0.0.0 --port 8000