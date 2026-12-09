#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python student_information_system/manage.py collectstatic --no-input
python student_information_system/manage.py migrate
python student_information_system/manage.py seed_jafr_data
