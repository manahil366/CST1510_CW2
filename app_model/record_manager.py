"""
record_manager.py - manages COVID records using a class
"""

from app_model.records import (
    add_record,
    delete_record,
    get_all_records,
    get_columns,
    update_record
)

class RecordManager:
    def __init__(self,conn):
        self.conn = conn

    def get_all(self):
        return get_all_records(self.conn)

    def get_columns(self):
        return get_columns(self.conn)

    def add(self, values):
        return add_record(self.conn, values)

    def update(self, row_id, column, new_value):
        return update_record(self.conn, row_id, column, new_value)

    def delete(self, row_id):
        return delete_record(self.conn, row_id)


