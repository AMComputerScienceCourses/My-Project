#!/bin/bash

export PGUSER="postgres"

# Create the database if it doesn't exist
psql -c "CREATE DATABASE fkcommerce"

# Create the extension if it doesn't exist
psql fkcommerce -c "CREATE EXTENSION IF NOT EXISTS \"uuid-ossp\";"