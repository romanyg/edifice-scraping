# Edifice Group's Listings Scraper & API
## Overview
This project consists of two components:

* __Scraper__: Extracts public property listings from https://repossessedhousesforsale.com/properties/ AND stores them into a JSON file.
* __API__: A simple RESTful-API that reads data from the JSON file.

## Setup
### Scraper
```
cd scraper
poetry install --no-root
playwright install
python scraper/main.py
```
### API
```
cd api
npm install
npm start
```
