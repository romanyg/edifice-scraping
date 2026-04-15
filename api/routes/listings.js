const express = require("express");
const fs = require("fs");
const path = require("path");

const router = express.Router();

// path to listings.json (one level up from /api)
const dataPath = path.join(__dirname, "../../listings.json");

router.get("/", (req, res) => {
    const rawData = fs.readFileSync(dataPath);
    let listings = JSON.parse(rawData);

    const { minPrice, maxPrice, location } = req.query;

    // helper to normalize price
    const parsePrice = (price) => {
    return Number(String(price).replace(/,/g, ""));
    };

    // Filter by price
    if (minPrice) {
      listings = listings.filter(
        (item) => parsePrice(item.price) >= Number(minPrice)
      );
    }

    if (maxPrice) {
      listings = listings.filter(
        (item) => parsePrice(item.price) <= Number(maxPrice)
      );
    }

    // Filter by location (case-insensitive)
    if (location) {
      listings = listings.filter((item) =>
        item.location.toLowerCase().includes(location.toLowerCase())
      );
    }

    res.json(listings);
})

module.exports = router;
