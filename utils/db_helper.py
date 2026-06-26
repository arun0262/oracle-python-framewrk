import oracledb
import pandas as pd
from config.db_config import DB_CONFIG

class OracleDB:

    def get_connection(self):

        dsn = oracledb.makedsn(
            DB_CONFIG["host"],
            DB_CONFIG["port"],
            service_name=DB_CONFIG["service_name"]
        )

        connection = oracledb.connect(
            user=DB_CONFIG["username"],
            password=DB_CONFIG["password"],
            dsn=dsn
        )

        return connection

    def execute_query(self, query):

        conn = self.get_connection()

        df = pd.read_sql(query, con=conn)

        conn.close()

        return df
        