# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** TEK Chansetha
- **Student ID:** e20220186
- **Learner Lab user name:** voclabs/user5623404=TEK_CHANSETHA
- **Date completed:** 23/12/2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?
   - DynamoDB uses a composite primary key consisting of Name as the partition key and Color as the sort key. Although both items have the same name, their colors are different, making each primary key combination unique. 

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.
   - DynamoDB uses HTTP POST for its API operations, including GetItem. API Gateway transforms the client's GET request into a POST request containing the information DynamoDB needs to retrieve the requested item.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?
   - A mapping template transforms the incoming API request into the JSON format required by DynamoDB. In the GET template, TableName is hardcoded as Fruits, Name comes from the URL path parameter, and Color comes from the query string parameter. The S identifier specifies that both key values are strings.

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?
   - The request cannot successfully retrieve the item because DynamoDB's GetItem operation requires both the partition key and sort key. Without the color parameter, the primary key is incomplete. The exact error response was not recorded.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.
   - One advantage is reduced maintenance and potentially lower costs because no application server or Lambda function is required. One limitation is that implementing complex business logic is difficult because the integration relies primarily on mapping templates and DynamoDB operations.


## Problems and how I solved them (optional)

Initially, the API resources contained only the GET method. I solved this by creating the POST method under /fruit and integrating it with DynamoDB's PutItem operation. I verified the solution by adding Grapes and successfully retrieving the new item. Both requests returned HTTP 200.

## AI note (optional)

I used AI to help configure the API Gateway integration and write the Python scripts. I verified its suggestions by executing the scripts in AWS CloudShell and checking the returned HTTP status codes and fruit data.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.