def comprehension_list_amount(transactions):

    my_list = [val["amount"] for val in transactions]
    return my_list

def total_spend_per_customer(transactions):

    # advance version comprehension
    # my_dict = {cust:sum(t["amount"] for t in transactions if t["customer"]==cust)
    #            for cust in {t["customer"] for t in transactions}} 
    # return my_dict

    # bit simple & cleaner version
    customer = {i["customer"] for i in transactions}
    my_dict1 = {cust:sum(item["amount"] for item in transactions if item["customer"]==cust) for cust in customer}
    return my_dict1 

    # without comprehension
    # my_dict = {}
    # for i in transactions:
    #     amt = i["amount"]
    #     cust = i["customer"]
    #     if cust not in my_dict:
    #         my_dict[cust] = 0
    #     my_dict[cust] += amt

    # print(my_dict)

def tot_spend_greater_than_hundred(amount):

    top_cust = [cust for cust, amt in amount.items() if amt > 100]
    return top_cust
    # for cust, amt in amount.items():
    #     print(cust,amt)
    
def sorted_list_of_tuple_by_total(tot_amount):

    sorted_list = sorted(tot_amount.items(), key=lambda tot_amount:tot_amount[1], reverse=True)
    return sorted_list

def invoice_string_list_comprehension(transactions):

    my_list = [
                f"TXN {i['txn_id']}:{i['customer']} spent {i['amount']} on {i['category']}" 
                for i in transactions
              ]
    
    return my_list

def total_per_category(transactions):

    my_list = {category:sum(i["amount"] for i in transactions if i["category"]==category)
               for category in {c["category"] for c in transactions}}    

    return my_list

transactions = [
    {"txn_id": 1, "customer": "A", "amount": 120.0, "category": "food"},
    {"txn_id": 2, "customer": "B", "amount": 80.5,  "category": "transport"},
    {"txn_id": 3, "customer": "A", "amount": 30.0,  "category": "food"},
    {"txn_id": 4, "customer": "C", "amount": 25.0,  "category": "stationery"},
    {"txn_id": 5, "customer": "B", "amount": 40.0,  "category": "food"},
    {"txn_id": 6, "customer": "D", "amount": 200.0, "category": "electronics"},
    {"txn_id": 7, "customer": "A", "amount": 75.0,  "category": "transport"},
]

my_list = comprehension_list_amount(transactions)
print("comprehension_list_amount :",my_list)
tot_amount = total_spend_per_customer(transactions)
print("total_spend_per_customer :",tot_amount)
total_spend = tot_spend_greater_than_hundred(tot_amount)
print("customer who spent more than 100 :",total_spend)
sorted_list = sorted_list_of_tuple_by_total(tot_amount)
print("sorted_list_of_tuple_by_total :",sorted_list)
invoice_string = invoice_string_list_comprehension(transactions)
print("invoice_string_list_comprehension :",invoice_string)
total_category = total_per_category(transactions)
print("total_per_category :",total_category)
