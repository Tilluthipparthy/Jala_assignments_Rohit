-- 1. customers in san jose with rating > 200
select * from cust where city='san jose' and rating>200;

-- 2. customers in san jose or rating > 200
select * from cust where city='san jose' or rating>200;

-- 3. orders with amount > 1000
select * from orders where amt>1000;

-- 4. salespeople in london with commission > 0.10
select snum,sname,city,comm from salespeople 
where city='london' and comm>0.10;

-- 5. customers except those rating<=100 unless city='rome'
select * from cust 
where not (rating<=100 and city!='rome');

-- 6. salespeople in barcelona or london
select * from salespeople where city in ('barcelona','london');

-- 7. salespeople with commission between (0.10,0.12) exclusive
select * from salespeople where comm>0.10 and comm<0.12;

-- 8. customers with null city
select * from cust where city is null;

-- 9. orders on 3rd or 4th oct 1994
select * from orders 
where odate in ('1994-10-03','1994-10-04');

-- 10. customers serviced by peel or motika
select c.* from cust c
join salespeople s on c.snum=s.snum
where s.sname in ('peel','motika');

-- 11. customers whose names begin with a or b
select * from cust where cname like 'a%' or cname like 'b%';

-- 12. orders with amt not 0 and not null
select * from orders where amt is not null and amt<>0;

-- 13. count salespeople listing orders
select count(distinct snum) from orders;

-- 14. largest order taken by each salesperson (datewise)
select odate, snum, max(amt) as max_amt 
from orders group by odate,snum;

-- 15. largest order >3000 for each salesperson
select snum, max(amt) as max_amt 
from orders 
where amt>3000 
group by snum;

-- 16. day with highest total ordered amount
select odate, sum(amt) as total 
from orders 
group by odate 
order by total desc limit 1;

-- 17. count orders on oct 3
select count(*) from orders 
where odate='1994-10-03';

-- 18. count distinct non-null cities in customers
select count(distinct city) from cust where city is not null;

-- 19. each customer’s smallest order
select cnum, min(amt) from orders group by cnum;

-- 20. first customer whose name begins with g
select * from cust 
where cname like 'g%' 
order by cname asc limit 1;

-- 21. message: for dd/mm/yy there are __ orders
select concat('for ', date_format(odate,'%d/%m/%y'),
' there are ', count(*),' orders') as result
from orders 
group by odate;

-- 22. orderno,snum, salesperson commission (12%)
select onum, snum, amt*0.12 as commission from orders;

-- 23. highest rating in each city
select concat('for the city ',city,
', the highest rating is : ', max(rating)) as result
from cust group by city;

-- 24. totals of orders each day desc
select odate, sum(amt) as total 
from orders 
group by odate 
order by total desc;

-- 25. combinations of salespeople & customers in same city
select s.sname, c.cname, s.city 
from salespeople s 
join cust c on s.city=c.city;

-- 26. name of customer for each order
select o.onum, c.cname 
from orders o 
join cust c on o.cnum=c.cnum;

-- 27. salesperson and customer for each order
select o.onum, s.sname, c.cname 
from orders o
join cust c on o.cnum=c.cnum
join salespeople s on o.snum=s.snum;

-- 28. customers serviced by salespeople with comm >0.12
select c.* from cust c
join salespeople s on c.snum=s.snum
where s.comm>0.12;

-- 29. salesperson commission for customers rating>100
select o.onum, o.snum, o.amt*0.12 as commission 
from orders o
join cust c on o.cnum=c.cnum
where c.rating>100;

-- 30. customer pairs with same rating
select c1.cname, c2.cname, c1.rating 
from cust c1 
join cust c2 
on c1.rating=c2.rating and c1.cnum<c2.cnum;

-- 31. combinations of 3 salespeople for every customer
select c.cname, s1.sname, s2.sname, s3.sname
from cust c
join salespeople s1
join salespeople s2
join salespeople s3
where s1.snum<s2.snum and s2.snum<s3.snum;

-- 32. customers located in cities where serres has customer
select * from cust 
where city in (
    select city from cust where snum=1002
);

-- 33. salespeople with multiple customers
select snum, count(*) 
from cust 
group by snum 
having count(*)>1;

-- 34. salespeople who serve only one customer
select snum from cust 
group by snum having count(*)=1;

-- 35. salespeople with more than one current order
select snum from orders 
group by snum 
having count(*)>1;

-- 36. salespeople with customers rated 300 (exists)
select * from salespeople s
where exists(
    select 1 from cust c 
    where c.snum=s.snum and c.rating=300
);

-- 37. salespeople with customers rated 300 (join)
select distinct s.* 
from salespeople s
join cust c on s.snum=c.snum
where c.rating=300;

-- 38. salespeople who have customers in their city but not assigned
select * from salespeople s
where exists (
 select 1 from cust c
 where c.city=s.city and c.snum<>s.snum
);

-- 39. customers whose rating > avg rating in san jose
select * from cust 
where rating > (
    select avg(rating) from cust where city='san jose'
);

-- 40. customers with same rating as hoffman
select * from cust 
where rating = (
    select rating from cust where cname='hoffman'
);

-- 41. extract all orders of motika
select o.* from orders o
join salespeople s on o.snum=s.snum
where s.sname='motika';

-- 42. orders > avg of oct 4
select * from orders 
where amt > (
    select avg(amt) from orders where odate='1994-10-04'
);

-- 43. avg commission of london salespeople
select avg(comm) from salespeople 
where city='london';

-- 44. orders attributed to salespeople of customers in london
select o.* from orders o
where o.snum in (
    select snum from cust where city='london'
);

-- 45. commissions of salespeople serving london customers
select s.sname, s.comm 
from salespeople s
where s.snum in (
    select snum from cust where city='london'
);

-- 46. customers whose cnum is 1000 above snum of serres
select * from cust 
where cnum = (
    select snum+1000 from salespeople where sname='serres'
);

-- 47. customers with orders on oct 3
select distinct c.* from cust c
join orders o on c.cnum=o.cnum
where o.odate='1994-10-03';

-- 48. salesperson with more than one customer
select s.snum, s.sname 
from salespeople s 
where s.snum in (
select snum from cust group by snum having count(*)>1
);

-- 49. orders with amount > any order on oct 6
select * from orders 
where amt > any (
    select amt from orders where odate='1994-10-06'
);

-- 50. customers whose rating higher than any customer in rome
select * from cust 
where rating > any (
    select rating from cust where city='rome'
);
