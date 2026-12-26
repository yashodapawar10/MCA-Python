orders = [
    {
        'id': 101,
        'customer': 'Asha',
        'status': 'DELIVERED',
        'items': [('keyboard', 2, 1499.0), ('mouse', 1, 599.0)]
    },
    {
        'id': 102,
        'customer': 'Ravi',
        'status': 'CANCELLED',
        'items': [('monitor', 1, 10999.0)]
    },
    {
        'id': 103,
        'customer': 'Asha',
        'status': 'DELIVERED',
        'items': [('cable', 5, 199.0)]
    },
    {
        'id': 104,
        'customer': 'Meera',
        'status': 'SHIPPED',
        'items': [('keyboard', 1, 1499.0), ('monitor', 1, 10999.0)]
    },
    {
        'id': 105,
        'customer': 'Ravi',
        'status': 'DELIVERED',
        'items': [('mouse', 3, 599.0)]
    }
]


def analyse(orders):
    revenue = {}
    products = {}
    customer_status = {}

    for order in orders:
        customer = order['customer']
        status = order['status']

        # Check customer delivery status
        if customer not in customer_status:
            customer_status[customer] = set()
        customer_status[customer].add(status)

        # Ignore cancelled orders
        if status == 'CANCELLED':
            continue

        # Calculate customer revenue
        if customer not in revenue:
            revenue[customer] = 0

        for item, quantity, price in order['items']:
            revenue[customer] += quantity * price

            # Count product quantity
            if item not in products:
                products[item] = 0
            products[item] += quantity

    # Find top 2 selling products
    top_products = sorted(
        products.items(),
        key=lambda x: (-x[1], x[0])
    )[:2]

    # Find fully delivered customers
    fully_delivered = sorted([
        customer
        for customer, statuses in customer_status.items()
        if statuses == {'DELIVERED'}
    ])

    return {
        'revenue': revenue,
        'top_products': top_products,
        'fully_delivered': fully_delivered
    }


result = analyse(orders)
print(result)