# Write your MySQL query statement below
select e.name 
from employee e join employee em
on e.id = em.managerId
group by em.managerId
having count(em.managerId) >= 5