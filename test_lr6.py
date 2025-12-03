from lr6 import *
def test_read_purchases():
    purchases = read_purchases('2025.txt')
    assert len(purchases) == 6
    assert purchases[0]['name'] == 'Apple'
    assert purchases[1]['price'] == 1000
    assert purchases[2]['category'] == 'other'
    assert purchases[3]['qty'] == 3

def test_count_errors():
    assert count_errors('2025.txt') == 6

def test_total_spent():
    purchases = read_purchases('2025.txt')
    assert total_spent(purchases) == 1065.66

def test_spent_by_category():
    purchases = read_purchases('2025.txt')
    spend = spent_by_category(purchases)
    assert spend['food'] == 12.3
    assert spend['other'] == 1003.36

def test_top_n_expensive():
    purchases = read_purchases('2025.txt')
    top = top_n_expensive(purchases, n = 3)
    assert top[0]['category'] == 'other'
    assert top[1]['price'] * top[1]['qty'] == 50
    assert top[2]['name'] == 'Bread'