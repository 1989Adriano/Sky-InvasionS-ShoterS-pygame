import sqlite3


class DBProxy:
    def __init__(self, db_name: str):
        """
        Initializes the DBProxy and connects to the SQLite database.
        Creates the 'dados' table if it does not already exist.
        
        :param db_name: The name of the SQLite database file.
        """
        self.connection = sqlite3.connect(db_name)        
        self.connection.execute(
            """
                CREATE TABLE IF NOT EXISTS dados(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                score INTEGER NOT NULL, 
                date TEXT NOT NULL)
            """
        )    

    def __enter__(self):
        """
        Context manager entry point.
        
        :return: The DBProxy instance.
        """
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Context manager exit point. Closes the database connection.
        
        :param exc_type: Exception type if an exception occurred.
        :param exc_val: Exception value if an exception occurred.
        :param exc_tb: Exception traceback if an exception occurred.
        """
        self.connection.close()

    def save(self, score_dict: dict):
        """
        Saves a score entry to the 'dados' table.
        
        :param score_dict: A dictionary containing 'name', 'score', and 'date'.
        """
        with self.connection:
            self.connection.execute('INSERT INTO dados (name, score, date) VALUES (?, ?, ?)', 
                                    (score_dict['name'], score_dict['score'], score_dict['date']))

    def retrieve_top10(self) -> list:
        """
        Retrieves the top 10 scores from the database, ordered by score in descending order.
        
        :return: A list of tuples, each representing a score entry.
        """
        return self.connection.execute('SELECT * FROM dados ORDER BY score DESC LIMIT 10').fetchall()    
        