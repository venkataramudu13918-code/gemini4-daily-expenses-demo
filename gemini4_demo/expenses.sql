


SELECT category, SUM(amount) AS total_amount
FROM daily_expenses
GROUP BY category; 

