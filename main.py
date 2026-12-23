from dotenv import load_dotenv

from etl.extract import extract_carts, extract_product, extract_user
from etl.load import load_to_db
from etl.transform import transform_carts, transform_product, transform_users

load_dotenv()

def run_pipeline():
    print("Starting Extraction From FAKESTOREAPI")
    product_df = extract_product()
    users_df = extract_user()
    carts_df = extract_carts()

    print("Starting Transformation")
    product_df = transform_product(product_df)
    users_df = transform_users(users_df)
    carts_df = transform_carts(carts_df)

    print("Loading to Destination DB")
    load_to_db(product_df, "products")
    load_to_db(users_df, "users")
    load_to_db(carts_df, "carts")

    print("ETL Pipeline Completed.") 

if __name__ == "__main__":
    run_pipeline()