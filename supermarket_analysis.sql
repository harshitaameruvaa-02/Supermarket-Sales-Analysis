-- 1. Total Sales
SELECT ROUND(SUM(Total), 2) AS Total_Sales
FROM supermarket;

-- 2. Total Bills
SELECT COUNT(Invoice_ID) AS Total_Bills
FROM supermarket;

-- 3. Total Quantity
SELECT SUM(Quantity) AS Total_Quantity
FROM supermarket;

-- 4. Average Sales
SELECT ROUND(AVG(Total), 2) AS Average_Sales
FROM supermarket;

-- 5. Highest Bill
SELECT MAX(Total) AS Highest_Bill
FROM supermarket;

-- 6. Lowest Bill
SELECT MIN(Total) AS Lowest_Bill
FROM supermarket;

-- 7. City-wise Sales
SELECT City, ROUND(SUM(Total), 2) AS Total_Sales
FROM supermarket
GROUP BY City;

-- 8. Product-wise Sales
SELECT Product_Line, ROUND(SUM(Total), 2) AS Total_Sales
FROM supermarket
GROUP BY Product_Line;

-- 9. Payment-wise Sales
SELECT Payment, ROUND(SUM(Total), 2) AS Total_Sales
FROM supermarket
GROUP BY Payment;

-- 10. Monthly Sales
SELECT strftime('%m', Date) AS Month,
       ROUND(SUM(Total), 2) AS Total_Sales
FROM supermarket
GROUP BY strftime('%m', Date);
