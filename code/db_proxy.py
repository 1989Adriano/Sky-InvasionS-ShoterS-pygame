import sqlite3


class DBProxy:
    def __init__(self, db_name: str):
        self.connection = sqlite3.connect(db_name)        
        self.connection.execute(
            """
                CREATE TABLE IF NOT EXISTS dados(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                score INTEGER NOT NULL, date TEXT NOT NULL)
            """
            )    

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.connection.close()

    def save(self, score_dict: dict):
        with self.connection:
            self.connection.execute('INSERT INTO dados (name, score, date) VALUES (?, ?, ?)', 
                                    (score_dict['name'], score_dict['score'], score_dict['date']))

    def retrieve_top10(self) -> list:
        return self.connection.execute('SELECT * FROM dados ORDER BY score DESC LIMIT 10').fetchall()    
        