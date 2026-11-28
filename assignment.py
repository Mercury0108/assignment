stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
def read_amount(text):
  text = text.strip()
  if text.isdigit() == False:
    raise ValueError('amount must be a whole number')
  elif (1 <= int(text) <= 10) == False:
    raise ValueError('amount must be from 1 to 10')
  else:
    return int(text)
def sell(stock, title, amount):
  if amount > stock[title]:
    raise ValueError(f'only {stock[title]} left')
  else:
    stock[title] -= amount
def handle_line(stock, line):
  c = 0
  for l in line:
    if l == ':':
      c += 1
  if c != 1:
    raise ValueError("use the format 'title: amount'")
  name, number = line.split(':')
  amount = read_amount(number)
  name = name.strip().lower()
  sell(stock, name, amount)
  return (name, amount)
sold = {}
accepted = 0
rejected = 0
while True:
  sale = input('Enter a sale: ')
  if sale.lower().strip() == 'done':
    break
  try:
    t = handle_line(stock, sale)
    title, amount = t
    sold[title] = sold.get(title, 0) + amount
    accepted += 1
    print(sale, '-> sold')
  except ValueError as error:
    rejected += 1
    print(sale, '->', error)
  except KeyError as error:
    rejected += 1
    print(sale, '-> unknown book', error)
print(f'Accepted sales: {accepted}')
print(f'Rejected sales: {rejected}')
print('Sold:')
outof = []
best = 0
bestseller = ''
for book, number in sold.items():
  if number > best:
    best = number
    bestseller = book
  print(f'   {book}: {number}')
for s in stock:
  if stock[s] == 0:
    outof.append(s)
print(f'Best seller: {bestseller} ({best} copies)')
outofstock = ', '.join(outof)
print('Out of stock:', outofstock)
"""
books = []
numbers = []
for book, number in sold.items():
  books.append(book)
  numbers.append(number)
best = max(numbers)
bestseller = books[numbers.index(best)]
"""
