def totaltransactionAmt(transactions):
    total_amt = 0
    for items in transactions:
        if items["status"]=="SUCCESS":
            total_amt += items["amount"] 
        
    return total_amt

def totAmtSpentbyCustomer(transactions):
    cust_total = {}
    for items in transactions:
        if items["status"]=="SUCCESS":
            cust = items["customer"]
            amt  = items["amount"]

            if cust not in cust_total:
                cust_total[cust] = 0
            cust_total[cust] += amt
    return cust_total

def sort_customer_by_totalspent():
    sort_list = totAmtSpentbyCustomer(transactions)
    my_list = list(sort_list.items())
    for i in range(len(my_list)):
        for j in range(i+1, len(my_list)):
            if my_list[i][1] < my_list[j][1]:
                my_list[i], my_list[j] = my_list[j], my_list[i]

    return my_list

def avg_transaction_amount(transactions):
    count = 0
    total_amt = 0
    for item in transactions:
        total_amt += item["amount"]
        count += 1
    avg_amt = total_amt / count
    return avg_amt

def count_of_transactions_by_status(transactions):
    status_count = {}
    for item in transactions:
        status = item["status"]
        if status not in status_count:
            status_count[status] = 0
        status_count[status]+=1
        # if item["status"]=="SUCCESS":
        #     status = item["status"]
        #     count1 += 1
        #     status_count[status] = count1
        # else:
        #     status = item["status"]
        #     count2 += 1
        #     status_count[status] = count2
            
    return status_count

transactions = [
    {"id": 1, "customer": "A", "amount": 120.0, "status": "SUCCESS"},
    {"id": 2, "customer": "B", "amount": 80.5, "status": "FAILED"},
    {"id": 3, "customer": "A", "amount": 30.0, "status": "SUCCESS"},
    {"id": 4, "customer": "C", "amount": 25.0, "status": "SUCCESS"},
    {"id": 5, "customer": "B", "amount": 40.0, "status": "SUCCESS"},
]
print(totaltransactionAmt(transactions))
print(totAmtSpentbyCustomer(transactions))
print(sort_customer_by_totalspent())
print(avg_transaction_amount(transactions))
print(count_of_transactions_by_status(transactions))

 