import pandas as pd


def transform_product(product_df):
    df = product_df.copy()

    df = df.rename(columns = {
        "id": "product_id",
        "title": "product_title",
        "price": "product_price",
        "category": "product_category",
        "description": "product_description"
    })

    df = df[["product_id", "product_title", "product_price", "product_category", "product_description"]]
    df["product_price"] = df["product_price"].astype(float)

    return df


def transform_users(users_df):
    df = users_df.copy()

    df["firstname"] = df["name"].apply(lambda x: x['firstname'])
    df["lastname"] = df["name"].apply(lambda x: x['lastname'])

    df["city"] = df["address"].apply(lambda x: x['city'])
    df["street"] = df["address"].apply(lambda x: x['street'])
    df["home_number"] = df["address"].apply(lambda x: x['number'])
    df["zipcode"] = df["address"].apply(lambda x: x['zipcode'])

    df = df.rename(columns={
        "id": "user_id",
        "username": "username",
        "email": "user_email",
        "phone": "user_phone_no"
    })

    df = df[["user_id", "username", "firstname", "lastname", "user_email", "user_phone_no", "city", "street", "home_number", "zipcode"]]
    return df

def transform_carts(carts_df):
    df = carts_df.copy()

    df = df.explode("products", ignore_index=True)
    df = df.dropna(subset=["products"]).copy()

    df["product_id"] = df["products"].apply(lambda x: x["productId"])
    df["quantity"] = df["products"].apply(lambda x: x["quantity"])

    df = df.rename(columns={
        "id": "cart_id",
        "userId": "user_id",
        "date": "date"
    })
    df = df[["cart_id", "user_id", "date", "product_id", "quantity"]]
    df["date"] = pd.to_datetime(df["date"]).dt.date

    return df
