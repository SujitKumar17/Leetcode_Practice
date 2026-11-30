#include <stdlib.h>

typedef struct {
    int n;
    int discount;
    int customerCount;
    int priceOf[201];   // priceOf[id] = price of product id
} Cashier;

Cashier* cashierCreate(int n, int discount, int* products, int productsSize,
                       int* prices, int pricesSize) {
    Cashier* obj = (Cashier*)calloc(1, sizeof(Cashier));
    if (obj == NULL) {
        return NULL;
    }

    obj->n = n;
    obj->discount = discount;
    obj->customerCount = 0;

    for (int i = 0; i < productsSize; i++) {
        obj->priceOf[products[i]] = prices[i];
    }

    return obj;
}

double cashierGetBill(Cashier* obj, int* product, int productSize,
                      int* amount, int amountSize) {
    double bill = 0.0;

    for (int i = 0; i < productSize; i++) {
        bill += (double)amount[i] * obj->priceOf[product[i]];
    }

    obj->customerCount++;

    // Every nth customer gets the discount
    if (obj->customerCount == obj->n) {
        bill = bill * (100 - obj->discount) / 100.0;
        obj->customerCount = 0;
    }

    return bill;
}

void cashierFree(Cashier* obj) {
    free(obj);
}

/**
 * Your Cashier struct will be instantiated and called as such:
 * Cashier* obj = cashierCreate(n, discount, products, productsSize, prices, pricesSize);
 * double param_1 = cashierGetBill(obj, product, productSize, amount, amountSize);
 * cashierFree(obj);
 */