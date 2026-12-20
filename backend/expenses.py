def monthly_total(expenses, start_date, end_date):
    total_amount = 0
    for item in expenses:
        if start_date <= item.date < end_date:
            if item.type == "debit":
                total_amount += item.amount
    return total_amount 
