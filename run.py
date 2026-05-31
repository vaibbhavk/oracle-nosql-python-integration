from borneo import NoSQLHandle, NoSQLHandleConfig, QueryRequest, TableRequest, TableLimits, State, PutRequest
from borneo.kv import StoreAccessTokenProvider


def get_connection():
   # replace the placeholder with the name of your host
    kvstore_endpoint = 'http://localhost:8080'
    provider = StoreAccessTokenProvider()
    # If using a secure store, uncomment the line below and pass the username,
    # password of the store to StoreAccessTokenProvider
    # provider = StoreAccessTokenProvider(username, password)
    return NoSQLHandle(NoSQLHandleConfig(kvstore_endpoint, provider))


def create_table(handle):
    statement = '''create table if not exists tickets (ticket_id LONG,
                                                           ticket_desc STRING,
                                                           primary key(ticket_id))'''
    request = TableRequest().set_statement(
        statement).set_table_limits(TableLimits(20, 10, 1))
    # Create the table, waiting for a total of 40000 milliseconds
    # and polling the service every 3000 milliseconds to see if table is active
    table_result = handle.do_table_request(request, 40000, 3000)
    table_result.wait_for_completion(handle, 40000, 3000)
    if (table_result.get_state() == State.ACTIVE):
        print('Created table: tickets')
    else:
        raise NameError(
            'Table tickets is in an unexpected state ' + str(table_result.get_state()))


def insert_record(handle, table_name, acct_data):
    request = PutRequest().set_table_name(table_name).set_value_from_json(acct_data)
    handle.put(request)
    print('Loaded a row into table: tickets')


def fetch_data(handle, sqlstmt):
    request = QueryRequest().set_statement(sqlstmt)
    print('Query results for: ' + sqlstmt)
    result = handle.query(request)
    for r in result.get_results():
        print('\t' + str(r))


def main():
    handle = None

    ticket1 = '''
    {
    "ticket_id":1001,
    "ticket_desc":"This is ticket 1"
    }
    '''

    ticket2 = '''
    {
    "ticket_id":1002,
    "ticket_desc":"This is ticket 2"
    }
    '''

    ticket3 = '''
    {
    "ticket_id":1003,
    "ticket_desc":"This is ticket 3"
    }
    '''

    handle = get_connection()

    print("Creating tickets table")
    create_table(handle)

    insert_record(handle, 'tickets', ticket1)
    insert_record(handle, 'tickets', ticket2)
    insert_record(handle, 'tickets', ticket3)

    sqlstmt = 'select * from tickets limit 2'
    print('Fetching 2 rows from the table:')
    fetch_data(handle, sqlstmt)
    if handle is not None:
        handle.close()


if __name__ == "__main__":
    main()
