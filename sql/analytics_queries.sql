--Overall churn rate
SELECT Count(*) as total_customers,
    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) as churned_customers,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) as churn_rate
FROM churn_status;
--Churn by Contract Type(CRITICAL!)
SELECT s.Contract,
    Count(*) as total,
    SUM(
        CASE
            WHEN c.Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) as churned_customers,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN c.Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) as churn_rate
FROM services s
    JOIN churn_status c ON s.customerID = c.customerID
GROUP BY s.Contract
ORDER BY churn_rate DESC;
--Revenue at Risk
SELECT SUM(
        CASE
            WHEN c.Churn = 'Yes' THEN b.MonthlyCharges
            ELSE 0
        END
    ) as monthly_revenue_at_risk,
    SUM(
        CASE
            WHEN c.Churn = 'Yes' THEN b.MonthlyCharges * 12
            ELSE 0
        END
    ) as total_revenue_lost
FROM billing b
    JOIN churn_status c ON b.customerID = c.customerID;
--High-value Customers at Risk
SELECT cust.customerID,
    b.MonthlyCharges,
    s.Contract,
    s.tenure
FROM customers cust
    JOIN billing b ON cust.customerID = b.customerID
    JOIN services s On cust.customerID = s.customerID
    JOIN churn_status c ON cust.customerID = c.customerID
WHERE c.Churn = 'Yes'
    AND b.MonthlyCharges > 70
ORDER BY b.MonthlyCharges DESC
LIMIT 20;