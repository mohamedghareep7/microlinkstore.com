# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import csv
import pandas as pd

# driver = webdriver.Chrome()

# all_products = []
# for pages in range(1,4):
#     print('page :' , pages)
#     driver.get(f'https://microlinkstore.com/collections/laptops?page={pages}')

#     container = driver.find_elements(By.XPATH , '//div[contains(@class , "product-card__content")]')
#     # print(container)

#     for items in container :
#         Brand = items.find_element(By.XPATH , './/span[@class="product-card__vendor"]').text
#         print('Brand :' , Brand)

#         description = items.find_element(By.XPATH , './/p[@class="product-card__title-p"]').text
#         print('discraption :' , description)

#         price = items.find_element(By.XPATH , './/span[@class="price"]').text
#         price_replace = price.replace('LE ' , '')
#         price_replace_coma = price_replace.replace(',' , '')
#         price_float = float(price_replace_coma)
#         # print(type(price_float))   # <class 'float'>
#         print('price :' , price_float)

#         try:
#             availability = items.find_element(By.XPATH , './/div[@class="microlink-card-stock is-in-stock"]').text
#             print('availability :' , availability)
#         except:
#             availability = 'no information'
#             print('availability :' , availability)

#         product_image = items.find_element(By.TAG_NAME , 'img').get_attribute('src')
#         print('product_image :' , product_image)

#         product_link = items.find_element(By.XPATH , './/a[@class="contents ml-card-gallery-link"]').get_attribute("href")
#         print('product_link :' , product_link)

#         print('='*20)

#         dict_products = {
#             'Brand' : Brand ,
#             'description' : description ,
#             'price' : price_float ,
#             'availability' : availability ,
#             'product_image' : product_image ,
#             'product_link' : product_link
#         }
#         all_products.append(dict_products)

# header = all_products[0].keys()
# path = 'all products.csv'
# with open (path , 'w' , encoding='utf-8' , newline='') as file :
#     writer = csv.DictWriter(file , header)
#     writer.writeheader()
#     writer.writerows(all_products)
# ====================================================

df = pd.read_csv("all products.csv")
pd.set_option('display.width', None)        # عدم تقييد عرض الجدول
print(df)
print('='*20)

query = df.query('price > 50000')
# print(query)
query.to_csv('query.csv', index=False, encoding='utf-8')

betwean = df[df['price'].between(20000,50000)]
# print(betwean)
betwean.to_csv('betwean.csv', index=False, encoding='utf-8')

top_5_highest_price = df.nlargest(5 , 'price')
# print(top_5_highest_price)
top_5_highest_price.to_csv('top_5_highest_price.csv', index=False, encoding='utf-8')

top_5_lowest_price = df.nsmallest(5 , 'price')
# print(top_5_lowest_price)
top_5_lowest_price.to_csv('top_5_lowest_price.csv', index=False, encoding='utf-8')

in_stock = df[df['availability'].isin(['In stock'])]
# print(in_stock)
in_stock.to_csv('in_stock.csv', index=False, encoding='utf-8')

out_of_stock = df[df['availability'].isin(['no information'])]
# print(out_of_stock)
out_of_stock.to_csv('out_of_stock.csv', index=False, encoding='utf-8')

search_words = df[df['description'].str.contains('Lenovo|Dell|hp', case=False, na=False)]
# print(search_words)
search_words.to_csv('search_words.csv', index=False, encoding='utf-8')

mean = df.groupby('Brand')['price'].mean()
print(mean)
mean.to_csv('mean.csv', index=True, encoding='utf-8')

items_count = df.groupby('Brand').size()
print(items_count)
items_count.to_csv('items_count.csv', index=True, encoding='utf-8')

# print(df.duplicated())
# print(df.isnull().sum())
