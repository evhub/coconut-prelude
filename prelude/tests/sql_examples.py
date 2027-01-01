#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa48ff2fa

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/sql_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
SQL from the tests of the simple-sql-parser package (by Jake Wheat and contributors,
under the BSD license), by its dialect and what it is, for test_sql_parser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

EXAMPLES: T.Dict[(_coconut.typing.Tuple[str, str]), str] = {  #8 (line in Coconut source)
    ("ansi2011", "statements"): """
create index a on tbl(c1)

create index a.b on sc.tbl (c1, c2)

create unique index a on tbl(c1)

grant all privileges on tbl1 to role1

grant all privileges on tbl1 to role1,role2

grant all privileges on tbl1 to role1 with grant option

grant all privileges on table tbl1 to role1

grant all privileges on domain mydom to role1

grant all privileges on type t1 to role1

grant all privileges on sequence s1 to role1

grant select on table t1 to role1

grant select(a,b) on table t1 to role1

grant delete on table t1 to role1

grant insert on table t1 to role1

grant insert(a,b) on table t1 to role1

grant update on table t1 to role1

grant update(a,b) on table t1 to role1

grant references on table t1 to role1

grant references(a,b) on table t1 to role1

grant usage on table t1 to role1

grant trigger on table t1 to role1

grant execute on specific function f to role1

grant select,delete on table t1 to role1

create role rolee

grant role1 to public

grant role1,role2 to role3,role4

grant role1 to role3 with admin option

drop role rolee

revoke select on t1 from role1

revoke grant option for select on t1 from role1,role2 cascade

revoke role1 from role2

revoke role1,role2 from role3,role4

revoke admin option for role1 from role2 cascade

start transaction

savepoint difficult_bit

release savepoint difficult_bit

commit

commit work

rollback

rollback work

rollback to savepoint difficult_bit

delete from t

delete from t as u

delete from t where x = 5

delete from t as u where u.x = 5

truncate table t

truncate table t continue identity

truncate table t restart identity

insert into t select * from u

insert into t(a,b,c) select * from u

insert into t default values

insert into t values(1,2)

insert into t values (1,2),(3,4)

insert into t values (default,null,array[],multiset[])

update t set a=b

update t set a=b, c=5

update t set a=b where a>5

update t as u set a=b where u.a>5

update t set (a,b)=(3,5)

create schema my_schema

drop schema my_schema

drop schema my_schema cascade

drop schema my_schema restrict

create table t (a int, b int);

create table t (a int not null);

create table t (a int constraint a_not_null not null);

create table t (a int unique);

create table t (a int primary key);

create table t (a int references u);

create table t (a int references u(a));

create table t (a int references u match full);

create table t (a int references u match partial);

create table t (a int references u match simple);

create table t (a int references u on update cascade );

create table t (a int references u on update set null );

create table t (a int references u on update set default );

create table t (a int references u on update no action );

create table t (a int references u on delete cascade );

create table t (a int references u on update cascade on delete restrict );

create table t (a int references u on delete restrict on update cascade );

create table t (a int check (a>5));

create table t (a int generated always as identity);

create table t (a int generated by default as identity);

create table t (a int generated always as identity
( start with 5 increment by 5 maxvalue 500 minvalue 5 cycle ));

create table t (a int generated always as identity
( start with -4 no maxvalue no minvalue no cycle ));

create table t (a int,
    a2 int generated always as (a * 2));

create table t (a int default 0);

create table t (a int, unique (a));

create table t (a int, constraint a_unique unique (a));

create table t (a int, b int, unique (a,b));

create table t (a int, b int, primary key (a,b));

create table t (a int, b int,
    foreign key (a,b) references u(c,d) match full on update cascade on delete restrict );

create table t (a int,
    constraint tfku1 foreign key (a) references u);

create table t (a int default 1 default 2);

create table t (a int not null default 2);

create table t (a int, b int,
    check (a > b));

create table t (a int, b int,
    constraint agtb check (a > b));

alter table t add column a int

alter table t alter column c set default 0

alter table t alter column c drop default

alter table t alter column c set not null

alter table t alter column c drop not null

alter table t alter column c set data type int;

alter table t drop column c

alter table t drop c cascade

alter table t drop c restrict

alter table t add constraint c unique (a,b)

alter table t add unique (a,b)

alter table t drop constraint c

alter table t drop constraint c restrict

drop table t

drop table t restrict

create view v as select * from t

create recursive view v as select * from t

create view v(a,b) as select * from t

create view v as select * from t with check option

create view v as select * from t with cascaded check option

create view v as select * from t with local check option

drop view v

drop view v cascade

create domain my_int int

create domain my_int as int

create domain my_int int default 0

create domain my_int int check (value > 5)

create domain my_int int constraint gt5 check (value > 5)

alter domain my_int set default 0

alter domain my_int drop default

alter domain my_int add check (value > 6)

alter domain my_int add constraint gt6 check (value > 6)

alter domain my_int drop constraint gt6

drop domain my_int

drop domain my_int cascade

create assertion t1_not_empty CHECK ((select count(*) from t1) > 0);

drop assertion t1_not_empty;

drop assertion t1_not_empty cascade;

create sequence seq

create sequence seq as bigint

create sequence seq as bigint start with 5

alter sequence seq restart

alter sequence seq restart with 5

alter sequence seq restart with 5 increment by 5

drop sequence seq

drop sequence seq restrict
""",  #302 (line in Coconut source)
    ("ansi2011", "queries"): """
select count(*) from t

select a, sum(c+d) as s
from t,u
where a > 5
group by a
having count(1) > 5
order by s

select a,sum(b) from t group by a

select a,b,sum(c) from t group by a,b

select * from t group by ()

select * from t group by grouping sets ((), (a))

select * from t group by cube(a,b)

select * from t group by rollup(a,b)

select * from t GROUP BY a

select * from t GROUP BY GROUPING SETS((a))

select * from t GROUP BY a,b,c

select * from t GROUP BY GROUPING SETS((a,b,c))

select * from t GROUP BY ROLLUP(a,b)

select * from t GROUP BY GROUPING SETS((a,b),
(a),
() )

select * from t GROUP BY ROLLUP(b,a)

select * from t GROUP BY GROUPING SETS((b,a),
(b),
() )

select * from t GROUP BY CUBE(a,b,c)

select * from t GROUP BY GROUPING SETS((a,b,c),
(a,b),
(a,c),
(b,c),
(a),
(b),
(c),
() )

select * from t GROUP BY ROLLUP(Province, County, City)

select * from t GROUP BY ROLLUP(Province, (County, City))

select * from t GROUP BY GROUPING SETS((Province, County, City),
(Province),
() )

select * from t GROUP BY GROUPING SETS((Province, County, City),
(Province, County),
(Province),
() )

select * from t GROUP BY a, ROLLUP(b,c)

select * from t GROUP BY GROUPING SETS((a,b,c),
(a,b),
(a) )

select * from t GROUP BY a, b, ROLLUP(c,d)

select * from t GROUP BY GROUPING SETS((a,b,c,d),
(a,b,c),
(a,b) )

select * from t GROUP BY ROLLUP(a), ROLLUP(b,c)

select * from t GROUP BY GROUPING SETS((a,b,c),
(a,b),
(a),
(b,c),
(b),
() )

select * from t GROUP BY ROLLUP(a), CUBE(b,c)

select * from t GROUP BY GROUPING SETS((a,b,c),
(a,b),
(a,c),
(a),
(b,c),
(b),
(c),
() )

select * from t GROUP BY CUBE(a,b), ROLLUP(c,d)

select * from t GROUP BY GROUPING SETS((a,b,c,d),
(a,b,c),
(a,b),
(a,c,d),
(a,c),
(a),
(b,c,d),
(b,c),
(b),
(c,d),
(c),
() )

select * from t GROUP BY a, ROLLUP(a,b)

select * from t GROUP BY GROUPING SETS((a,b),
(a) )

select * from t GROUP BY Region,
ROLLUP(Sales_Person, WEEK(Sales_Date)),
CUBE(YEAR(Sales_Date), MONTH (Sales_Date))

select * from t GROUP BY ROLLUP (Region, Sales_Person, WEEK(Sales_Date),
YEAR(Sales_Date), MONTH(Sales_Date) )

SELECT WEEK(SALES_DATE) AS WEEK,
DAYOFWEEK(SALES_DATE) AS DAY_WEEK,
SALES_PERSON, SUM(SALES) AS UNITS_SOLD
FROM SALES
WHERE WEEK(SALES_DATE) = 13
GROUP BY WEEK(SALES_DATE), DAYOFWEEK(SALES_DATE), SALES_PERSON
ORDER BY WEEK, DAY_WEEK, SALES_PERSON

SELECT WEEK(SALES_DATE) AS WEEK,
DAYOFWEEK(SALES_DATE) AS DAY_WEEK,
SALES_PERSON, SUM(SALES) AS UNITS_SOLD
FROM SALES
WHERE WEEK(SALES_DATE) = 13
GROUP BY ROLLUP ( WEEK(SALES_DATE), DAYOFWEEK(SALES_DATE), SALES_PERSON )
ORDER BY WEEK, DAY_WEEK, SALES_PERSON

SELECT WEEK(SALES_DATE) AS WEEK,
DAYOFWEEK(SALES_DATE) AS DAY_WEEK,
SALES_PERSON, SUM(SALES) AS UNITS_SOLD
FROM SALES
WHERE WEEK(SALES_DATE) = 13
GROUP BY CUBE ( WEEK(SALES_DATE), DAYOFWEEK(SALES_DATE), SALES_PERSON )
ORDER BY WEEK, DAY_WEEK, SALES_PERSON

SELECT SALES_PERSON,
MONTH(SALES_DATE) AS MONTH,
SUM(SALES) AS UNITS_SOLD
FROM SALES
GROUP BY GROUPING SETS ( (SALES_PERSON, MONTH(SALES_DATE)),
()
)
ORDER BY SALES_PERSON, MONTH

SELECT WEEK(SALES_DATE) AS WEEK,
DAYOFWEEK(SALES_DATE) AS DAY_WEEK,
SUM(SALES) AS UNITS_SOLD
FROM SALES
GROUP BY ROLLUP ( WEEK(SALES_DATE), DAYOFWEEK(SALES_DATE) )
ORDER BY WEEK, DAY_WEEK

SELECT MONTH(SALES_DATE) AS MONTH,
REGION,
SUM(SALES) AS UNITS_SOLD
FROM SALES
GROUP BY ROLLUP ( MONTH(SALES_DATE), REGION )
ORDER BY MONTH, REGION

SELECT MONTH(SALES_DATE) AS MONTH,
REGION,
SUM(SALES) AS UNITS_SOLD,
MAX(SALES) AS BEST_SALE,
CAST(ROUND(AVG(DECIMALx(SALES)),2) AS DECIMAL(5,2)) AS AVG_UNITS_SOLD
FROM SALES
GROUP BY CUBE(MONTH(SALES_DATE),REGION)
ORDER BY MONTH, REGION

select a from t

select all a from t

select distinct a from t

select 1

select a

select a,b

select 1+2,3+4

select a as a, /*comment*/ b as b

select a a, b b

select a + b * c

select * from t

select t.* from t

select t.*, a as b, u.* from t

select a from t where a = 5

select a,sum(b) from t group by a having sum(b) > 5

select a from t order by a

select a from t order by a, b

select a from t order by a asc

select a from t order by a desc, b desc

select a from t order by a desc nulls first, b desc nulls last

select a from t offset 5 rows fetch next 10 rows only

select a from t offset 5 rows;

select a from t fetch next 10 row only;

select a from t offset 5 row fetch first 10 row only

select a from t union select b from u

select a from t intersect select b from u

select a from t except all select b from u

select a from t union distinct corresponding select b from u

select a from t union select a from t union select a from t

with u as (select a from t) select a from u

with u(b) as (select a from t) select a from u

with x as (select a from t),
     u as (select a from x)
select a from u

with recursive u as (select a from t) select a from u

values (1,2),(3,4)

table tbl

(select *  from t)

SELECT SalesQuota, SUM(SalesYTD) TotalSalesYTD,
   GROUPING(SalesQuota) AS Grouping
FROM Sales.SalesPerson
GROUP BY ROLLUP(SalesQuota);

select a from f(a)

select a from t,u

select a from s.t

select a from lateral a

select a from lateral a,b

select a from a, lateral b

select a from a natural join lateral b

select a from lateral a natural join lateral b

select a from t inner join u on expr

select a from t join u on expr

select a from t left join u on expr

select a from t right join u on expr

select a from t full join u on expr

select a from t cross join u

select a from t natural inner join u

select a from t inner join u using(a,b)

select a from (select a from t)

select a from t as u

select a from t u

select a from t u(b)

select a from (t cross join u) as u

select a from t cross join u cross join v
""",  #606 (line in Coconut source)
    ("mysql", "expressions"): """
`test`
""",  #609 (line in Coconut source)
    ("mysql", "queries"): """
select * from t limit 5
""",  #612 (line in Coconut source)
    ("odbc", "expressions"): """
{d '2000-01-01'}

{t '12:00:01.1'}

{ts '2000-01-01 12:00:01.1'}

{fn CHARACTER_LENGTH(string_exp)}

{fn EXTRACT(day from t)}

{fn now()}

{fn CONVERT('2000-01-01', SQL_DATE)}

{fn CONVERT({fn CURDATE()}, SQL_DATE)}
""",  #629 (line in Coconut source)
    ("odbc", "queries"): """
select * from {oj t1 left outer join t2 on expr}

select {fn CONVERT(cint,SQL_BIGINT)} from t;
""",  #634 (line in Coconut source)
    ("oracle", "expressions"): """
cast (a as varchar2(3 char))

cast (a as varchar2(3 byte))
""",  #639 (line in Coconut source)
    ("oracle", "statements"): """
create table t (a varchar2(55 BYTE));
""",  #642 (line in Coconut source)
    ("postgres", "queries"): """
SELECT name, (SELECT max(pop) FROM cities
WHERE cities.state = states.name)
   FROM states;

SELECT ROW(1,2.5,'this is a test');

SELECT ROW(t.*, 42) FROM t;

SELECT ROW(t.f1, t.f2, 42) FROM t;

SELECT getf1(CAST(ROW(11,'this is a test',2.5) AS myrowtype));

SELECT ROW(1,2.5,'this is a test') = ROW(1, 3, 'not the same');

SELECT ROW(tablex.*) IS NULL FROM tablex;

SELECT true OR somefunc();

SELECT somefunc() OR true;

SELECT * FROM t1 CROSS JOIN t2;

SELECT * FROM t1 INNER JOIN t2 ON t1.num = t2.num;

SELECT * FROM t1 INNER JOIN t2 USING (num);

SELECT * FROM t1 NATURAL INNER JOIN t2;

SELECT * FROM t1 LEFT JOIN t2 ON t1.num = t2.num;

SELECT * FROM t1 LEFT JOIN t2 USING (num);

SELECT * FROM t1 RIGHT JOIN t2 ON t1.num = t2.num;

SELECT * FROM t1 FULL JOIN t2 ON t1.num = t2.num;

SELECT * FROM t1 LEFT JOIN t2 ON t1.num = t2.num AND t2.value = 'xxx';

SELECT * FROM t1 LEFT JOIN t2 ON t1.num = t2.num WHERE t2.value = 'xxx';

SELECT * FROM some_very_long_table_name s
JOIN another_fairly_long_name a ON s.id = a.num;

SELECT * FROM people AS mother JOIN people AS child
ON mother.id = child.mother_id;

SELECT * FROM my_table AS a CROSS JOIN my_table AS b;

SELECT * FROM (my_table AS a CROSS JOIN my_table) AS b;

SELECT * FROM getfoo(1) AS t1;

SELECT * FROM foo
    WHERE foosubid IN (
                        SELECT foosubid
                        FROM getfoo(foo.fooid) z
                        WHERE z.fooid = foo.fooid
                      );

SELECT * FROM foo, LATERAL (SELECT * FROM bar WHERE bar.id = foo.bar_id) ss;

SELECT * FROM foo, bar WHERE bar.id = foo.bar_id;

SELECT m.name
FROM manufacturers m LEFT JOIN LATERAL get_product_names(m.id) pname ON true
WHERE pname IS NULL;

SELECT * FROM fdt WHERE c1 > 5

SELECT * FROM fdt WHERE c1 IN (1, 2, 3)

SELECT * FROM fdt WHERE c1 IN (SELECT c1 FROM t2)

SELECT * FROM fdt WHERE c1 IN (SELECT c3 FROM t2 WHERE c2 = fdt.c1 + 10)

SELECT * FROM fdt WHERE c1 BETWEEN
    (SELECT c3 FROM t2 WHERE c2 = fdt.c1 + 10) AND 100

SELECT * FROM fdt WHERE EXISTS (SELECT c1 FROM t2 WHERE c2 > fdt.c1)

SELECT * FROM test1;

SELECT x FROM test1 GROUP BY x;

SELECT x, sum(y) FROM test1 GROUP BY x;

SELECT product_id, p.name, (sum(s.units) * p.price) AS sales
    FROM products p LEFT JOIN sales s USING (product_id)
    GROUP BY product_id, p.name, p.price;

SELECT x, sum(y) FROM test1 GROUP BY x HAVING sum(y) > 3;

SELECT x, sum(y) FROM test1 GROUP BY x HAVING x < 'c';

SELECT a, b, c FROM t

SELECT tbl1.a, tbl2.a, tbl1.b FROM t

SELECT tbl1.*, tbl2.a FROM t

SELECT a AS value, b + c AS sum FROM t

SELECT a "value", b + c AS sum FROM t

SELECT DISTINCT select_list t

VALUES (1, 'one'), (2, 'two'), (3, 'three');

SELECT 1 AS column1, 'one' AS column2
UNION ALL
SELECT 2, 'two'
UNION ALL
SELECT 3, 'three';

SELECT * FROM (VALUES (1, 'one'), (2, 'two'), (3, 'three')) AS t (num,letter);

WITH RECURSIVE t(n) AS (
    VALUES (1)
  UNION ALL
    SELECT n+1 FROM t WHERE n < 100
)
SELECT sum(n) FROM t

WITH RECURSIVE t(n) AS (
    SELECT 1
  UNION ALL
    SELECT n+1 FROM t
)
SELECT n FROM t --LIMIT 100;

SELECT f.title, f.did, d.name, f.date_prod, f.kind
    FROM distributors d, films f
    WHERE f.did = d.did

SELECT kind, sum(len) AS total
    FROM films
    GROUP BY kind
    HAVING sum(len) < interval '5 hours';

SELECT * FROM distributors ORDER BY name;

SELECT * FROM distributors ORDER BY 2;

SELECT distributors.name
    FROM distributors
    WHERE distributors.name LIKE 'W%'
UNION
SELECT actors.name
    FROM actors
    WHERE actors.name LIKE 'W%';

WITH t AS (
    SELECT random() as x FROM generate_series(1, 3)
  )
SELECT * FROM t
UNION ALL
SELECT * FROM t

SELECT m.name AS mname, pname
FROM manufacturers m, LATERAL get_product_names(m.id) pname;

SELECT m.name AS mname, pname
FROM manufacturers m LEFT JOIN LATERAL get_product_names(m.id) pname ON true;

SELECT 2+2;
""",  #809 (line in Coconut source)
    ("ansi2011", "expressions"): """
'a regular string literal'

'something' ' some more' 'and more'

'something'
' some more' 	 'and more'

'something' -- a comment
' some more' /*another comment*/ 'and more'

'a quote: '', stuff'

''

_francais 'français'

N'something'

n'something'

U&'something'

X'7f7f7f'

11

11.11

11E23

11E+23

11E-23

11.11E23

11.11E+23

11.11E-23

+11E23

+11E+23

+11E-23

+11.11E23

+11.11E+23

+11.11E-23

-11E23

-11E+23

-11E-23

-11.11E23

-11.11E+23

-11.11E-23

11.11e23

interval '1'

interval '1' day

interval '1' day(3)

interval + '1' day(3)

interval - '1' second(2,2)

interval '1' year to month

interval '1' year(4) to second(2,3)

true

false

unknown

test

_test

t1

a.b

a.b.c

"quoted iden"

"quoted "" iden"

U&"quoted iden"

U&"quoted "" iden"

cast('(1,2)' as row(a int,b char))

(3)

((3))

:hostparam

:hostparam indicator :another_host_param

?

:h[3]

null

array[]

multiset[]

default

module.a.b

cast(a as int)

next value for a.b

f(something).a

something[3]

(something(a))[x]

(something(a))[x][y]

element(something)

a + b

a - b

a * b

a / b

+a

-a

a or b

a and b

not a

(a or b)

array[1,2,3]

array[a,b,c]

array(select * from t)

array(select * from t order by a)

3

3.

3.3

.3

3.e3

3.3e3

.3e3

3e3

3e+3

3e-3

'string'

'string with a '' quote'

'1'

interval '3' day

interval '3' day (3)

interval '3 weeks'

iden1

"quoted identifier"

"from"

count(*)

ROW(t.*,42)

t.a

f()

f(a)

f(a,b)

case a when 1 then 2 end

case a when 1 then 2 when 3 then 4 end

case a when 1 then 2 when 3 then 4 else 5 end

case when a=1 then 2 when a=3 then 4 else 5 end

case a when 1,2 then 10 when 3,4 then 20 end

CONVERT(datetime, '2017-08-25')

a + b * c

a * b + c

not not a

cast('1' as int)

int '3'

cast('1' as double precision)

cast('1' as float(8))

cast('1' as decimal(15,2))

double precision '3'

exists (select a from t)

(select a from t)

a in (select a from t)

a not in (select a from t)

a > all (select a from t)

a = some (select a from t)

a <= any (select a from t)

a is null

a is not null

a is true

a is not true

a is false

a is not false

a is unknown

a is not unknown

a is distinct from b

a is not distinct from b

a like b

a not like b

a is similar to b

a is not similar to b

a overlaps b

a between b and c

a not between b and c

(1,2)

extract(day from t)

substring(x from 1 for 2)

substring(x from 1)

substring(x for 2)

substring(x from 1 for 2 collate C)

POSITION( string1 IN string2 )

CONVERT(char_value USING conversion_char_name)

TRANSLATE(char_value USING translation_name)

OVERLAY(string PLACING embedded_string FROM start)

OVERLAY(string PLACING embedded_string FROM start FOR length)

trim(from target_string)

trim(leading from target_string)

trim(trailing from target_string)

trim(both from target_string)

trim(leading 'x' from target_string)

trim(trailing 'y' from target_string)

trim(both 'z' from target_string collate C)

sum(a order by a)

sum(all a)

count(distinct a)

max(a) over ()

count(*) over ()

max(a) over (partition by b)

max(a) over (partition by b,c)

sum(a) over (order by b)

sum(a) over (order by b desc,c)

sum(a) over (partition by b order by c)

sum(a) over (partition by b order by c range unbounded preceding)

sum(a) over (partition by b order by c range 5 preceding)

sum(a) over (partition by b order by c range current row)

sum(a) over (partition by b order by c rows 5 following)

sum(a) over (partition by b order by c range unbounded following)

sum(a) over (partition by b order by c
range between 5 preceding and 5 following)

(a)

(a + b)
"""}  #1181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #8 (line in Coconut source)

__all__ = ["EXAMPLES",]  #1184 (line in Coconut source)
