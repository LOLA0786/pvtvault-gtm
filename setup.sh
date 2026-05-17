#!/bin/bash

mkdir -p backend/app
mkdir -p backend/app/api
mkdir -p backend/app/core
mkdir -p backend/app/agents
mkdir -p backend/app/governance
mkdir -p backend/app/memory
mkdir -p backend/app/models
mkdir -p backend/app/services
mkdir -p backend/app/workflows
mkdir -p backend/app/db

mkdir -p frontend

mkdir -p infra

touch backend/app/main.py
touch backend/app/__init__.py

touch backend/requirements.txt
touch backend/.env

touch infra/docker-compose.yml

echo "Foundation created."
