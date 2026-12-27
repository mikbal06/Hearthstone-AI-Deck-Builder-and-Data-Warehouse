from extract import extract_hearthstone_cards, extract_hearthstone_metadata
from transformation import transform_hearthstone_cards
import os 


def load_secrets():
    if "DATABRICKS_RUNTIME_VERSION" in os.environ:
        from databricks.sdk.runtime import dbutils
        for key in ["BLIZZARD_CLIENT_ID", "BLIZZARD_CLIENT_SECRET"]:
            os.environ[key] = dbutils.secrets.get("hearthstone", key)

def main (): 
    load_secrets()
    extract_hearthstone_cards()
    extract_hearthstone_metadata()
    transform_hearthstone_cards()

if __name__ == "__main__":
    main()
