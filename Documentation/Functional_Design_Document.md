# Functional Design Document

## Project Title
Student Record and Academic Management System – Modular Programming and Persistent Data Management

## Objective
Develop a modular, menu-driven Python application to manage student information and academic records with persistent storage.

## Problem
Student details, marks and attendance must be stored in an organised way and remain available after the application closes.

## Functions
- Register, search, update and delete student records.
- Calculate average marks and grades.
- Calculate average attendance.
- Generate and save report cards.
- Save and load records using JSON.

## Inputs
Roll number, registration number, name, department, email, address, subject names, marks and attendance percentages.

## Processing
Validate data, store records by unique roll number, calculate academic results and prepare report cards.

## Outputs
Student details, average marks, grade, average attendance and saved report cards.

## Storage
Student records: `Student_Data/students.json`. Report cards: `Reports/`.

## Assumptions
- Roll numbers are unique.
- Marks and attendance are percentages from 0 to 100.
- Average marks and average attendance use arithmetic means.
- Grade scale implemented: A+ (90+), A (80+), B (70+), C (60+), D (50+), F (below 50). This is an implementation assumption; the assignment does not provide an official scale.
