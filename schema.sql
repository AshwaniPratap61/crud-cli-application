use DE_Practice;
go

if object_id('dbo.PracticeOrders', 'U') is null
begin

    create table dbo.PracticeOrders(
        OrderID int identity(1,1) primary key,
        CustomerID int not null,
        ProductName varchar(100) not null,
        Quantity int not null check (Quantity > 0),
        UnitPrice decimal(10,2) not null check (UnitPrice >= 0),
        OrderDate date not null default (cast(getdate() as date)),
        Status varchar(20) not null default 'Pending'
            check (Status in ('Pending', 'Shipped', 'Delivered', 'Cancelled'))
    );

end;
