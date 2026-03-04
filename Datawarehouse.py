# Databricks notebook source
# MAGIC %md
# MAGIC # Incremental Loading
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC create database sales

# COMMAND ----------

# DBTITLE 1,Create orders table
# MAGIC %sql
# MAGIC CREATE DATABASE IF NOT EXISTS sales;
# MAGIC
# MAGIC DROP TABLE IF EXISTS sales.orders;
# MAGIC
# MAGIC CREATE TABLE sales.orders (
# MAGIC     OrderID INT,
# MAGIC     OrderDate DATE,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     RegionID INT,
# MAGIC     RegionName STRING,
# MAGIC     Country STRING,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DOUBLE,
# MAGIC     TotalAmount DOUBLE
# MAGIC );
# MAGIC
# MAGIC
# MAGIC INSERT INTO sales.orders VALUES
# MAGIC (1,  '2024-02-01', 101, 'Alice Johnson','alice@example.com',  201, 'Laptop', 'Electronics', 301, 'North America', 'USA', 2, 800.00, 1600.00),
# MAGIC (2,  '2024-02-02', 102, 'Bob Smith','bob@example.com', 202, 'Smartphone','Electronics', 302, 'Europe','Germany', 1, 500.00,500.00),
# MAGIC (3,  '2024-02-03', 103, 'Charlie Brown','charlie@example.com',203, 'Tablet','Electronics', 303, 'Asia', 'India', 3, 300.00,  900.00),
# MAGIC (4,  '2024-02-04', 101, 'Alice Johnson','alice@example.com',  204, 'Headphones','Accessories', 301, 'North America', 'USA', 1, 150.00,  150.00),
# MAGIC (5,  '2024-02-05', 104, 'David Lee','david@example.com',  205, 'Gaming Console', 'Electronics', 302, 'Europe','France',  1, 400.00,  400.00),
# MAGIC (6,  '2024-02-06', 102, 'Bob Smith','bob@example.com', 206, 'Smartwatch','Electronics', 303, 'Asia','China',2, 200.00,  400.00),
# MAGIC (7,  '2024-02-07', 105, 'Eve Adams','eve@example.com',201, 'Laptop','Electronics', 301, 'North America', 'Canada',  1, 800.00,  800.00),
# MAGIC (8, '2024-02-08', 106, 'Frank Miller','frank@example.com',207, 'Monitor','Accessories', 302, 'Europe', 'Italy',   2, 250.00,  500.00),
# MAGIC (9, '2024-02-09', 107, 'Grace White','grace@example.com',208, 'Keyboard','Accessories', 303, 'Asia', 'Japan',   3, 100.00,  300.00),
# MAGIC (10, '2024-02-10', 104, 'David Lee','david@example.com',209, 'Mouse', 'Accessories', 301, 'North America', 'USA', 1,  50.00,   50.00);

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sales.orders

# COMMAND ----------

# MAGIC %md
# MAGIC # Data Warehouse
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC create database salesDWH

# COMMAND ----------

# MAGIC %md
# MAGIC ### Staging Layer

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE  or REPLACE  table salesDWH_stg_sales
# MAGIC AS
# MAGIC SELECT *
# MAGIC FROM sales.orders
# MAGIC where OrderDate> '2024-02-10';

# COMMAND ----------

# MAGIC %md
# MAGIC #Transformation

# COMMAND ----------

# MAGIC %sql
# MAGIC create view salesDWH_tr_stg as
# MAGIC select * from salesDWH_stg_sales
# MAGIC where quantity is not null

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from salesDWH_stg_sales

# COMMAND ----------

# MAGIC %md
# MAGIC # core layer

# COMMAND ----------

# MAGIC %sql
# MAGIC create or replace table salesDWH.core_sales
# MAGIC (
# MAGIC     OrderID INT,
# MAGIC     OrderDate DATE,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     RegionID INT,
# MAGIC     RegionName STRING,
# MAGIC     Country STRING,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DOUBLE,
# MAGIC     TotalAmount DOUBLE
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into  table salesDWH.core_sales
# MAGIC select * from salesDWH_stg_sales

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from salesDWH.core_sales

# COMMAND ----------

# MAGIC %md
# MAGIC #DWH Core Layer Display

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from salesDWH.core_sales

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC INSERT INTO sales.orders VALUES
# MAGIC (11,'2024-02-11', 108, 'Hannah Green','hannah@example.com', 210, 'Wireless Earbuds', 'Accessories', 302, 'Europe', 'Spain', 2, 120.00, 240.00),
# MAGIC (12, '2024-02-12', 109, 'Ian Black', 'ian@example.com',201, 'Laptop','Electronics', 303, 'Asia',   'India',  1, 800.00, 800.00),
# MAGIC (13, '2024-02-13', 105, 'Eve Adams',  'eve@example.com', 202, 'Smartphone', 'Electronics', 301, 'North America', 'Canada', 1, 500.00, 500.00),
# MAGIC (14, '2024-02-14', 110, 'Jack Wilson',   'jack@example.com', 211, 'External Hard Drive', 'Accessories', 302, 'Europe', 'UK', 2, 150.00, 300.00),
# MAGIC (15,'2024-02-15', 101, 'Alice Johnson', 'alice@example.com',203, 'Tablet', 'Electronics', 301, 'North America', 'USA', 1, 300.00, 300.00)

# COMMAND ----------

# MAGIC %sql
# MAGIC create database sales_new

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE DATABASE IF NOT EXISTS sales_new;
# MAGIC
# MAGIC DROP TABLE IF EXISTS sales_new.orders;
# MAGIC
# MAGIC CREATE TABLE sales_new.orders (
# MAGIC     OrderID INT,
# MAGIC     OrderDate DATE,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     RegionID INT,
# MAGIC     RegionName STRING,
# MAGIC     Country STRING,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DOUBLE,
# MAGIC     TotalAmount DOUBLE
# MAGIC );
# MAGIC
# MAGIC
# MAGIC INSERT INTO sales_new.orders  VALUES
# MAGIC (1,  '2024-02-01', 101, 'Alice Johnson','alice@example.com',  201, 'Laptop', 'Electronics', 301, 'North America', 'USA', 2, 800.00, 1600.00),
# MAGIC (2,  '2024-02-02', 102, 'Bob Smith','bob@example.com', 202, 'Smartphone','Electronics', 302, 'Europe','Germany', 1, 500.00,500.00),
# MAGIC (3,  '2024-02-03', 103, 'Charlie Brown','charlie@example.com',203, 'Tablet','Electronics', 303, 'Asia', 'India', 3, 300.00,  900.00),
# MAGIC (4,  '2024-02-04', 101, 'Alice Johnson','alice@example.com',  204, 'Headphones','Accessories', 301, 'North America', 'USA', 1, 150.00,  150.00),
# MAGIC (5,  '2024-02-05', 104, 'David Lee','david@example.com',  205, 'Gaming Console', 'Electronics', 302, 'Europe','France',  1, 400.00,  400.00),
# MAGIC (6,  '2024-02-06', 102, 'Bob Smith','bob@example.com', 206, 'Smartwatch','Electronics', 303, 'Asia','China',2, 200.00,  400.00),
# MAGIC (7,  '2024-02-07', 105, 'Eve Adams','eve@example.com',201, 'Laptop','Electronics', 301, 'North America', 'Canada',  1, 800.00,  800.00),
# MAGIC (8, '2024-02-08', 106, 'Frank Miller','frank@example.com',207, 'Monitor','Accessories', 302, 'Europe', 'Italy',   2, 250.00,  500.00),
# MAGIC (9, '2024-02-09', 107, 'Grace White','grace@example.com',208, 'Keyboard','Accessories', 303, 'Asia', 'Japan',   3, 100.00,  300.00),
# MAGIC (10, '2024-02-10', 104, 'David Lee','david@example.com',209, 'Mouse', 'Accessories', 301, 'North America', 'USA', 1,  50.00,   50.00);

# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC #Order Datawarehouse

# COMMAND ----------

# MAGIC %sql
# MAGIC create database orders_DWH

# COMMAND ----------

# MAGIC %md
# MAGIC #staging layer

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE  or REPLACE  table orders_DWH.stg_sales
# MAGIC AS
# MAGIC SELECT *
# MAGIC FROM sales_new.orders

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from orders_DWH.stg_sales

# COMMAND ----------

# MAGIC %md
# MAGIC # Transformation 

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC create view orders_DWH_trf_stg as
# MAGIC select * from orders_DWH.stg_sales
# MAGIC where quantity is not null

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from orders_dwh_trf_stg

# COMMAND ----------

# MAGIC %md
# MAGIC # core layer
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC #Dimcustomers
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table orders_dwh.dimcustomers

# COMMAND ----------

# MAGIC %sql
# MAGIC create table orders_dwh.dimcustomers
# MAGIC (CustomerID int,
# MAGIC dimcustomersk int,
# MAGIC CustomerName string,
# MAGIC customeremail string)

# COMMAND ----------

# MAGIC %sql
# MAGIC select *,row_number() over(order by CustomerID) as dimcustomersk from  (
# MAGIC select distinct(CustomerID) as customerid,try_cast(CustomerName as string) as CustomerName,CustomerEmail from orders_dwh_trf_stg) as a
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC create or replace view orders_dwh.vw_dimcustomers as
# MAGIC with cts as (
# MAGIC     select distinct
# MAGIC         CustomerID      as customerid,
# MAGIC         try_cast(customername as string) as customername,
# MAGIC         CustomerEmail   as customeremail
# MAGIC     from orders_dwh_trf_stg
# MAGIC )
# MAGIC select
# MAGIC     customerid,
# MAGIC     customername,
# MAGIC     customeremail,
# MAGIC     row_number() over(order by customerid) as dimcustomersk
# MAGIC from cts;

# COMMAND ----------

# DBTITLE 1,Cell 36
# MAGIC %sql
# MAGIC insert into orders_dwh.dimcustomers
# MAGIC (
# MAGIC   dimcustomersk,
# MAGIC   customerid,
# MAGIC   customername,
# MAGIC   customeremail
# MAGIC )
# MAGIC select
# MAGIC   dimcustomersk,
# MAGIC   customerid,
# MAGIC   customername,
# MAGIC   customeremail
# MAGIC from orders_dwh.vw_dimcustomers

# COMMAND ----------

# MAGIC %sql
# MAGIC select
# MAGIC   dimcustomersk,
# MAGIC   customerid,
# MAGIC   customername,
# MAGIC   customeremail
# MAGIC from orders_dwh.vw_dimcustomers 

# COMMAND ----------

# MAGIC %md
# MAGIC # DIMPRODUCT
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC create table orders_dwh.dimproduct
# MAGIC (productid int,
# MAGIC productname string,
# MAGIC ProductCategory string,
# MAGIC productsk int
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC
# MAGIC create or replace view orders_dwh.vw_dimproducts as
# MAGIC with cts as (
# MAGIC     select distinct
# MAGIC         ProductID      as productid,
# MAGIC         try_cast(productname as string) as Productname,
# MAGIC         ProductCategory  as ProductCategory
# MAGIC     from orders_dwh_trf_stg
# MAGIC )
# MAGIC select
# MAGIC     productid,
# MAGIC     Productname,
# MAGIC     ProductCategory,
# MAGIC     row_number() over(order by productid) as productsk
# MAGIC from cts;
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into orders_dwh.dimproduct
# MAGIC (
# MAGIC   productsk,
# MAGIC   productid,
# MAGIC   Productname,
# MAGIC   ProductCategory
# MAGIC )
# MAGIC select
# MAGIC     productsk,
# MAGIC     productid,
# MAGIC     Productname,
# MAGIC     ProductCategory
# MAGIC from orders_dwh.vw_dimproducts;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from orders_dwh.dimproduct

# COMMAND ----------

# MAGIC %md
# MAGIC ###DIMREGION
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table orders_dwh.dimregion

# COMMAND ----------

# MAGIC %sql
# MAGIC create table orders_dwh.dimregion
# MAGIC (Regionid int,
# MAGIC Regionname string,
# MAGIC Country string,
# MAGIC Regionsk int
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC create or  replace view orders_dwh.vw_dimregion as
# MAGIC select *,row_number() over(order by regionid) as regionsk
# MAGIC from (
# MAGIC     select distinct regionid,regionname,country
# MAGIC     from orders_dwh_trf_stg
# MAGIC ) as a
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from  orders_dwh.vw_dimregion

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into orders_dwh.dimregion
# MAGIC (
# MAGIC   regionsk,
# MAGIC   regionid,
# MAGIC   regionname,
# MAGIC   country
# MAGIC )
# MAGIC select
# MAGIC   regionsk,
# MAGIC   regionid,
# MAGIC   regionname,
# MAGIC   country
# MAGIC   from orders_dwh.vw_dimregion
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from orders_dwh.dimregion

# COMMAND ----------

# MAGIC %md
# MAGIC ###DIMDATE

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE  table orders_dwh.dimdate
# MAGIC (
# MAGIC   orderdate date,
# MAGIC   datekey int
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC create or replace view orders_dwh.vw_dimdate as
# MAGIC with cts as (select distinct orderdate
# MAGIC from orders_dwh_trf_stg)
# MAGIC select *,row_number() over(order by orderdate) as datekey
# MAGIC from cts

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into orders_dwh.dimdate
# MAGIC (
# MAGIC   datekey,
# MAGIC   orderdate
# MAGIC )
# MAGIC select
# MAGIC   datekey,
# MAGIC   orderdate
# MAGIC from orders_dwh.vw_dimdate

# COMMAND ----------

# MAGIC %md
# MAGIC ###FACT TABLE

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE orders_dwh.Factsales
# MAGIC (
# MAGIC   orderid int,
# MAGIC   quantity decimal,
# MAGIC   unitprice DECIMAL,
# MAGIC   totalamount DECIMAL,
# MAGIC   customersk int,
# MAGIC   productsk int,
# MAGIC   regionsk int,
# MAGIC   datekey int
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC select f.orderid,f.quantity,f.unitprice,
# MAGIC f.totalamount,dc. dimcustomersk,dp.productsk,dr.Regionsk,
# MAGIC dd.datekey
# MAGIC from orders_DWH.stg_sales f
# MAGIC left join orders_dwh.dimcustomers dc
# MAGIC on f.CustomerID=dc.CustomerID
# MAGIC left join orders_dwh.dimproduct dp
# MAGIC on f.ProductID=dp.productid
# MAGIC left join orders_dwh.dimdate dd
# MAGIC on f.OrderDate=dd.orderdate
# MAGIC left join orders_dwh.dimregion dr
# MAGIC on f.Country=dr.Country
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC #Implementing SCD

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table sales_scd.orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE DATABASE IF NOT EXISTS sales_scd;
# MAGIC
# MAGIC DROP TABLE IF EXISTS sales_scd.orders;
# MAGIC
# MAGIC CREATE TABLE sales_scd.orders (
# MAGIC     OrderID INT,
# MAGIC     OrderDate DATE,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     RegionID INT,
# MAGIC     RegionName STRING,
# MAGIC     Country STRING,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DOUBLE,
# MAGIC     TotalAmount DOUBLE
# MAGIC )
# MAGIC
# MAGIC
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC INSERT INTO sales_scd.orders VALUES
# MAGIC (1,  '2024-02-01', 101, 'Alice Johnson','alice@example.com',  201, 'Laptop', 'Electronics', 301, 'North America', 'USA', 2, 800.00, 1600.00),
# MAGIC (2,  '2024-02-02', 102, 'Bob Smith','bob@example.com', 202, 'Smartphone','Electronics', 302, 'Europe','Germany', 1, 500.00,500.00),
# MAGIC (3,  '2024-02-03', 103, 'Charlie Brown','charlie@example.com',203, 'Tablet','Electronics', 303, 'Asia', 'India', 3, 300.00,  900.00),
# MAGIC (4,  '2024-02-04', 101, 'Alice Johnson','alice@example.com',  204, 'Headphones','Accessories', 301, 'North America', 'USA', 1, 150.00,  150.00),
# MAGIC (5,  '2024-02-05', 104, 'David Lee','david@example.com',  205, 'Gaming Console', 'Electronics', 302, 'Europe','France',  1, 400.00,  400.00),
# MAGIC (6,  '2024-02-06', 102, 'Bob Smith','bob@example.com', 206, 'Smartwatch','Electronics', 303, 'Asia','China',2, 200.00,  400.00),
# MAGIC (7,  '2024-02-07', 105, 'Eve Adams','eve@example.com',201, 'Laptop','Electronics', 301, 'North America', 'Canada',  1, 800.00,  800.00),
# MAGIC (8, '2024-02-08', 106, 'Frank Miller','frank@example.com',207, 'Monitor','Accessories', 302, 'Europe', 'Italy',   2, 250.00,  500.00),
# MAGIC (9, '2024-02-09', 107, 'Grace White','grace@example.com',208, 'Keyboard','Accessories', 303, 'Asia', 'Japan',   3, 100.00,  300.00),
# MAGIC (10, '2024-02-10', 104, 'David Lee','david@example.com',209, 'Mouse', 'Accessories', 301, 'North America', 'USA', 1,  50.00,   50.00);

# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC ##SCD Type-1

# COMMAND ----------

# MAGIC %sql
# MAGIC create or replace table sales_scd.dimproduct
# MAGIC (productid int,
# MAGIC productname string,
# MAGIC ProductCategory string
# MAGIC )

# COMMAND ----------

# MAGIC %sql
# MAGIC create or replace view sales_scd.vw_dimproduct
# MAGIC as
# MAGIC select distinct productid,productname,ProductCategory
# MAGIC from sales_scd.orders
# MAGIC where OrderDate> '2024-02-10'
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into sales_scd.dimproduct
# MAGIC select * from sales_scd.vw_dimproduct
# MAGIC     
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO sales_scd.orders VALUES
# MAGIC (1,  '2024-02-11', 101, 'Alice Johnson','alice@example.com', 201, 'Gaming laptop', 'Electronics', 301, 'North America', 'USA', 2, 800.00, 1600.00),
# MAGIC (2,  '2024-02-12', 102, 'Bob Smith','bob@example.com', 232, 'Earpod ','Electronics', 302, 'Europe','Germany', 1, 500.00,500.00)

# COMMAND ----------



# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sales_scd.vw_dimproduct

# COMMAND ----------

# MAGIC %md
# MAGIC MERGE SCD type-1
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC merge into sales_scd.dimproduct tr
# MAGIC using sales_scd.vw_dimproduct se
# MAGIC on tr.productid=se.productid
# MAGIC when matched then update set *
# MAGIC when not matched then insert *
# MAGIC     
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sales_scd.dimproduct