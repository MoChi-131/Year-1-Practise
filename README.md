# Product Similarity Recommendation Program

This program reads customer purchase history, builds item vectors, calculates
cosine-based angles between items, and recommends similar products based on
query input.

## How it works:
- history.txt is used to build item–customer vectors
- angles between item vectors are calculated using cosine similarity
- queries.txt contains shopping cart items
- for each item, the closest matching item (smallest angle) is recommended
- outputs are in out.txt in each test case files

## Run:
python assignment.py

## Requirements:
Python 3.x
NumPy

## Purpose:
A simple recommendation system created for Year 1 coursework to practise
vector operations, file handling, and basic algorithm design.
