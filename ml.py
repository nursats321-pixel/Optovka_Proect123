def predict_product(purchase_price, sale_price):
    profit = sale_price - purchase_price
    
    if profit > 1000:
        return 'good'
    
    elif profit > 0:
        return 'medium'
    
    else:
        return 'bad'