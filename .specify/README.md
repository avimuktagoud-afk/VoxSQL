# VoxSQL Spec Kit

## Project

VoxSQL – Offline Voice-to-SQL Database Assistant

## Goal

Build a CPU-first, offline AI assistant that converts natural language
(voice/text) into executable SQL queries and stores/retrieves data from
SQLite without any cloud services.

## Core Workflow

Voice/Text
↓

Speech Recognition (Whisper.cpp)

↓

Small Language Model (Qwen2.5/TinyLlama)

↓

SQL Generation

↓

SQL Validation

↓

SQLite

↓

Results

## Deliverables

- Offline execution
- CPU-only inference
- SQLite integration
- Safe SQL execution
- Structured JSON output