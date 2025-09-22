Make an API query with limit and offset parameters.

LIMIT:
The LIMIT clause or parameter specifies the maximum number of records to be returned in a single query or response. It defines the "page size."
For example, if you set LIMIT 10, the query will return at most 10 records. This corresponds to the number of items displayed on one page of results.
OFFSET:
The OFFSET clause or parameter specifies the number of records to skip from the beginning of the result set before starting to fetch the records that will be returned. It determines the starting point of the current page.
For example, if you set OFFSET 20 with a LIMIT 10, the query will skip the first 20 records and then return the next 10 records (i.e., records 21 through 30).
The OFFSET is typically calculated based on the desired page number and the LIMIT (page size). For instance, for page N and a LIMIT of P, the OFFSET would be (N - 1) * P