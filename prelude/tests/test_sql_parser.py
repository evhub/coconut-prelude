#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a6c4e27

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_sql_parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.SQL.SimpleSQL. The trees and errors that are expected are
those of the Haskell package's tests.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

import pytest  #8 (line in Coconut source)

import prelude.Language.SQL.SimpleSQL as SQL  #10 (line in Coconut source)
from prelude.Data.Either import fromRight  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import ansi2011  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import Iden  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import makeSelect  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import mysql  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import Name  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import oracle  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import parseQueryExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import parseScalarExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import parseStatement  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import parseStatements  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import postgres  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import prettyError  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import prettyQueryExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import prettyScalarExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import prettyStatement  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import prettyStatements  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import QueryExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import ScalarExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import sqlserver  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import Statement  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import toQueryExpr  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL import TRSimple  #13 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import BlockComment  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Identifier  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import InvalidToken  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import lexSQL  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import lexSQLWithPositions  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import LineComment  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import PositionalArg  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import PrefixedVariable  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import prettyTokens  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import SqlNumber  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import SqlString  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Symbol  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import tokenListWillPrintAndLex  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Whitespace  #37 (line in Coconut source)
from prelude.tests.sql_examples import EXAMPLES  #53 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #54 (line in Coconut source)
from prelude.Text.Read import read  #55 (line in Coconut source)

odbc = ansi2011._replace(diOdbc=True)  #57 (line in Coconut source)

_DIALECTS = {  #59 (line in Coconut source)
    "ansi2011": ansi2011,  #60 (line in Coconut source)
    "postgres": postgres,  #61 (line in Coconut source)
    "mysql": mysql,  #62 (line in Coconut source)
    "oracle": oracle,  #63 (line in Coconut source)
    "odbc": odbc}  #64 (line in Coconut source)
_KINDS: T.Dict[str, T.Any] = {  #66 (line in Coconut source)
    "expressions": (parseScalarExpr, prettyScalarExpr),  #67 (line in Coconut source)
    "queries": (parseQueryExpr, prettyQueryExpr),  #68 (line in Coconut source)
    "statements": (parseStatement, prettyStatement)}  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def parsed(kind: str, d: T.Any, text: str) -> T.Any:  #73 (line in Coconut source)
    return _coconut_tail_call_of(_KINDS[kind][0])(d, "", nothing, text)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #73 (line in Coconut source)


@pytest.mark.parametrize("dialect, kind", EXAMPLES.keys())  #77 (line in Coconut source)
def test_round_trips(dialect, kind):  #78 (line in Coconut source)
    """Printing SQL that was parsed gives SQL that parses to the same."""  #79 (line in Coconut source)
    d = _DIALECTS[dialect]  #80 (line in Coconut source)
    _, pretty = _KINDS[kind]  #81 (line in Coconut source)
    trees = [  #82 (line in Coconut source)
        (sql, parsed(kind, d, sql))  #83 (line in Coconut source)
        for sql in EXAMPLES[(dialect, kind)].strip().split("\n\n")]  #84 (line in Coconut source)
    assert [(sql, str(tree.x)) for sql, tree in trees if (isinstance)(tree, Left)] == []  #86 (line in Coconut source)
    assert [  #87 (line in Coconut source)
        sql for sql, tree in trees if parsed(kind, d, pretty(d, tree.x)) != tree  #88 (line in Coconut source)
        ] == []  #89 (line in Coconut source)



@pytest.mark.parametrize(  #92 (line in Coconut source)
    "sql, expected", [  #93 (line in Coconut source)
        ("3.3e-3", 'NumLit "3.3e-3"'),  #95 (line in Coconut source)
        ("'a '' b'", '''StringLit "'" "'" "a '' b"'''),  #96 (line in Coconut source)
        ("'a'\n'b'", '''StringLit "'" "'" "ab"'''), (  #97 (line in Coconut source)
            "interval '3' day (3)",  #99 (line in Coconut source)
            'IntervalLit {ilSign = Nothing, ilLiteral = "3", ilFrom = Itf "day" (Just (3,Nothing)), ilTo = Nothing}'), (  #100 (line in Coconut source)
            "interval -'1' year to month",  #103 (line in Coconut source)
            'IntervalLit {ilSign = Just Minus, ilLiteral = "1", ilFrom = Itf "year" Nothing, '  #104 (line in Coconut source)
            + 'ilTo = Just (Itf "month" Nothing)}'), (  #105 (line in Coconut source)
            "interval '3 weeks'",  #108 (line in Coconut source)
            'TypedLit (TypeName [Name Nothing "interval"]) "3 weeks"'),  #109 (line in Coconut source)
        ("a.\"b c\"", 'Iden [Name Nothing "a", Name (Just ("\\"","\\"")) "b c"]'),  #111 (line in Coconut source)
        (":h indicator :i", 'HostParameter ":h" (Just ":i")'), (  #112 (line in Coconut source)
            "case a when 1,2 then b else c end",  #114 (line in Coconut source)
            'Case {caseTest = Just (Iden [Name Nothing "a"]), '  #115 (line in Coconut source)
            + 'caseWhens = [([NumLit "1",NumLit "2"],Iden [Name Nothing "b"])], '  #116 (line in Coconut source)
            + 'caseElse = Just (Iden [Name Nothing "c"])}'), (  #117 (line in Coconut source)
            "cast(a as decimal(8,3))",  #120 (line in Coconut source)
            'Cast (Iden [Name Nothing "a"]) (PrecScaleTypeName [Name Nothing "decimal"] 8 3)'), (  #121 (line in Coconut source)
            "decimal(8,3) '3.2'",  #124 (line in Coconut source)
            'TypedLit (PrecScaleTypeName [Name Nothing "decimal"] 8 3) "3.2"'), (  #125 (line in Coconut source)
            "1 + 2 * 3 - -x",  #128 (line in Coconut source)
            'BinOp (BinOp (NumLit "1") [Name Nothing "+"] (BinOp (NumLit "2") [Name Nothing "*"] (NumLit "3"))) '  #129 (line in Coconut source)
            + '[Name Nothing "-"] (PrefixOp [Name Nothing "-"] (Iden [Name Nothing "x"]))'), (  #130 (line in Coconut source)
            "not a is not null and b",  #133 (line in Coconut source)
            'BinOp (PrefixOp [Name Nothing "not"] (PostfixOp [Name Nothing "is not null"] (Iden [Name Nothing "a"]))) '  #134 (line in Coconut source)
            + '[Name Nothing "and"] (Iden [Name Nothing "b"])'), (  #135 (line in Coconut source)
            "a not between 1 and 2 and b",  #138 (line in Coconut source)
            'BinOp (SpecialOp [Name Nothing "not between"] [Iden [Name Nothing "a"],NumLit "1",NumLit "2"]) '  #139 (line in Coconut source)
            + '[Name Nothing "and"] (Iden [Name Nothing "b"])'), (  #140 (line in Coconut source)
            "a not in (select b from t)",  #143 (line in Coconut source)
            'In False (Iden [Name Nothing "a"]) (InQueryExpr (Select {qeSetQuantifier = SQDefault, '  #144 (line in Coconut source)
            + 'qeSelectList = [(Iden [Name Nothing "b"],Nothing)], qeFrom = [TRSimple [Name Nothing "t"]], '  #145 (line in Coconut source)
            + 'qeWhere = Nothing, qeGroupBy = [], qeHaving = Nothing, qeOrderBy = [], qeOffset = Nothing, '  #146 (line in Coconut source)
            + 'qeFetchFirst = Nothing}))'), (  #147 (line in Coconut source)
            "substring(x from 1 for 2)",  #150 (line in Coconut source)
            'SpecialOpK [Name Nothing "substring"] (Just (Iden [Name Nothing "x"])) '  #151 (line in Coconut source)
            + '[("from",NumLit "1"),("for",NumLit "2")]'), (  #152 (line in Coconut source)
            "trim(leading from y)",  #155 (line in Coconut source)
            'SpecialOpK [Name Nothing "trim"] Nothing '  #156 (line in Coconut source)
            + '''[("leading",StringLit "'" "'" " "),("from",Iden [Name Nothing "y"])]'''), (  #157 (line in Coconut source)
            "count(distinct a order by b desc) filter (where c)",  #160 (line in Coconut source)
            'AggregateApp {aggName = [Name Nothing "count"], aggDistinct = Distinct, aggArgs = [Iden [Name Nothing "a"]], '  #161 (line in Coconut source)
            + 'aggOrderBy = [SortSpec (Iden [Name Nothing "b"]) Desc NullsOrderDefault], '  #162 (line in Coconut source)
            + 'aggFilter = Just (Iden [Name Nothing "c"])}'), (  #163 (line in Coconut source)
            "sum(a) over (partition by b order by c rows between 1 preceding and current row)",  #166 (line in Coconut source)
            'WindowApp {wnName = [Name Nothing "sum"], wnArgs = [Iden [Name Nothing "a"]], '  #167 (line in Coconut source)
            + 'wnPartition = [Iden [Name Nothing "b"]], '  #168 (line in Coconut source)
            + 'wnOrderBy = [SortSpec (Iden [Name Nothing "c"]) DirDefault NullsOrderDefault], '  #169 (line in Coconut source)
            + 'wnFrame = Just (FrameBetween FrameRows (Preceding (NumLit "1")) Current)}'), (  #170 (line in Coconut source)
            "a = any (table t)",  #173 (line in Coconut source)
            'QuantifiedComparison (Iden [Name Nothing "a"]) [Name Nothing "="] CPAny (Table [Name Nothing "t"])')])  #174 (line in Coconut source)
def test_expressions(sql, expected):  #178 (line in Coconut source)
    """(the expected values are written as Haskell shows them)"""  #179 (line in Coconut source)
    assert parseScalarExpr(ansi2011, "", nothing, sql) == Right(  #180 (line in Coconut source)
        read(expected, ScalarExpr))  #181 (line in Coconut source)



@pytest.mark.parametrize(  #185 (line in Coconut source)
    "sql, expected", [(  #186 (line in Coconut source)
            "select a x, count(*) as n from t natural left outer join u v (w) group by a, rollup(b, c) limit 3",  #189 (line in Coconut source)
            'Select {qeSetQuantifier = SQDefault, qeSelectList = [(Iden [Name Nothing "a"],Just (Name Nothing "x")),'  #190 (line in Coconut source)
            + '(App [Name Nothing "count"] [Star],Just (Name Nothing "n"))], '  #191 (line in Coconut source)
            + 'qeFrom = [TRJoin (TRSimple [Name Nothing "t"]) True JLeft (TRAlias (TRSimple [Name Nothing "u"]) '  #192 (line in Coconut source)
            + '(Alias (Name Nothing "v") (Just [Name Nothing "w"]))) Nothing], qeWhere = Nothing, '  #193 (line in Coconut source)
            + 'qeGroupBy = [SimpleGroup (Iden [Name Nothing "a"]),Rollup [SimpleGroup (Iden [Name Nothing "b"]),'  #194 (line in Coconut source)
            + 'SimpleGroup (Iden [Name Nothing "c"])]], qeHaving = Nothing, '  #195 (line in Coconut source)
            + 'qeOrderBy = [], qeOffset = Nothing, qeFetchFirst = Just (NumLit "3")}'), (  #196 (line in Coconut source)
            "table a union all table b intersect table c;",  #199 (line in Coconut source)
            'QueryExprSetOp {qe0 = Table [Name Nothing "a"], qeCombOp = Union, qeSetQuantifier = All, '  #200 (line in Coconut source)
            + 'qeCorresponding = Respectively, qe1 = QueryExprSetOp {qe0 = Table [Name Nothing "b"], '  #201 (line in Coconut source)
            + 'qeCombOp = Intersect, qeSetQuantifier = SQDefault, qeCorresponding = Respectively, '  #202 (line in Coconut source)
            + 'qe1 = Table [Name Nothing "c"]}}'), (  #203 (line in Coconut source)
            "with recursive a (b) as (values (1), (2)) table a",  #206 (line in Coconut source)
            'With {qeWithRecursive = True, qeViews = [(Alias (Name Nothing "a") (Just [Name Nothing "b"]),'  #207 (line in Coconut source)
            + 'Values [[NumLit "1"],[NumLit "2"]])], qeQueryExpression = Table [Name Nothing "a"]}')])  #208 (line in Coconut source)
def test_queries(sql, expected):  #212 (line in Coconut source)
    assert parseQueryExpr(postgres, "", nothing, sql) == Right(read(expected, QueryExpr))  #213 (line in Coconut source)



def test_statements():  #216 (line in Coconut source)
    sql = """
        create table t (
            a int not null default 0,
            b varchar(10 characters) references u (c) on delete cascade,
            constraint k primary key (a, b)
        );
        insert into t (a) values (1);
        commit
    """  #225 (line in Coconut source)
    assert parseStatements(ansi2011, "", nothing, sql) == Right([  #226 (line in Coconut source)
        read(shown, Statement)  #227 (line in Coconut source)
        for shown in (  #228 (line in Coconut source)
            'CreateTable [Name Nothing "t"] ['  #229 (line in Coconut source)
            + 'TableColumnDef (ColumnDef (Name Nothing "a") (Just (TypeName [Name Nothing "int"])) '  #230 (line in Coconut source)
            + '[ColConstraintDef Nothing ColNotNullConstraint,'  #231 (line in Coconut source)
            + 'ColConstraintDef Nothing (ColDefaultClause (DefaultClause (NumLit "0")))]),'  #232 (line in Coconut source)
            + 'TableColumnDef (ColumnDef (Name Nothing "b") '  #233 (line in Coconut source)
            + '(Just (PrecLengthTypeName [Name Nothing "varchar"] 10 Nothing (Just PrecCharacters))) '  #234 (line in Coconut source)
            + '[ColConstraintDef Nothing (ColReferencesConstraint [Name Nothing "u"] (Just (Name Nothing "c")) '  #235 (line in Coconut source)
            + 'DefaultReferenceMatch DefaultReferentialAction RefCascade)]),'  #236 (line in Coconut source)
            + 'TableConstraintDef (Just [Name Nothing "k"]) (TablePrimaryKeyConstraint [Name Nothing "a",Name Nothing "b"])'  #237 (line in Coconut source)
            + '] False',  #238 (line in Coconut source)
            'Insert [Name Nothing "t"] (Just [Name Nothing "a"]) (InsertQuery (Values [[NumLit "1"]]))',  #239 (line in Coconut source)
            "Commit")])  #240 (line in Coconut source)
    assert parseStatements(ansi2011, "", nothing, "") == Right([])  #243 (line in Coconut source)
    assert parseStatement(ansi2011, "", nothing, ";") == Right(SQL.EmptyStatement())  #244 (line in Coconut source)



def test_layout():  #247 (line in Coconut source)
    query = parseQueryExpr(  #248 (line in Coconut source)
        ansi2011,  #249 (line in Coconut source)
        "",  #250 (line in Coconut source)
        nothing,  #251 (line in Coconut source)
        "select a, case when b then c else d end x from t join u using (a), (select * from v) w "  #252 (line in Coconut source)
        + "where a > 3 and b between 1 and 2 and c order by a desc fetch first 5 rows only")  #253 (line in Coconut source)
    assert prettyQueryExpr(ansi2011, fromRight(T.cast(T.Any, None), query)) == """
select a, case when b then c else d end as x
from t inner join u using (a),
     (select * from v) as w
where a > 3
      and b between 1 and 2
      and c
order by a desc
fetch first 5 rows only
""".strip()  #264 (line in Coconut source)
    drops = [  #265 (line in Coconut source)
        SQL.DropTable([Name(nothing, x),], SQL.Cascade()) for x in "ab"]  #266 (line in Coconut source)
    assert (  #268 (line in Coconut source)
        prettyStatements(ansi2011, drops)  #269 (line in Coconut source)
        == "drop table a cascade;\n\ndrop table b cascade;\n")  #270 (line in Coconut source)
    assert prettyStatement(ansi2011, SQL.EmptyStatement()) == ";\n"  #272 (line in Coconut source)



def test_made_queries():  #275 (line in Coconut source)
    query = toQueryExpr(  #276 (line in Coconut source)
        makeSelect._replace(  #277 (line in Coconut source)
            msSelectList=[(Iden([Name(nothing, "a"),]), nothing),],  #278 (line in Coconut source)
            msFrom=[TRSimple([Name(Just(('"', '"')), "my table"),]),],  #279 (line in Coconut source)
            msFetchFirst=Just(SQL.NumLit("3"))))  #280 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        prettyQueryExpr(postgres, query).split()  #284 (line in Coconut source)
        == 'select a from "my table" limit 3'.split())  #285 (line in Coconut source)
    assert (  #287 (line in Coconut source)
        parseQueryExpr(postgres, "", nothing, prettyQueryExpr(postgres, query))  #288 (line in Coconut source)
        == Right(query))  #289 (line in Coconut source)
    commented = SQL.QEComment([SQL.BlockComment("made up"),], query)  #291 (line in Coconut source)
    assert prettyQueryExpr(postgres, commented).startswith("/* made up */\nselect")  #292 (line in Coconut source)



def test_dialects():  #295 (line in Coconut source)
    """What a keyword can be depends on the dialect."""  #296 (line in Coconut source)
    without = ansi2011._replace(  #297 (line in Coconut source)
        diKeywords=[k for k in ansi2011.diKeywords if k != "date"])  #298 (line in Coconut source)
    as_name = ansi2011._replace(diIdentifierKeywords=["date",])  #300 (line in Coconut source)
    as_function = ansi2011._replace(diAppKeywords=["date", *ansi2011.diAppKeywords])  #301 (line in Coconut source)
    def _coconut_lambda_0(d, sql):  #302 (line in Coconut source)
        return (isinstance)(parseQueryExpr(d, "", nothing, sql), Right)  #302 (line in Coconut source)

    works = _coconut_lambda_0  #302 (line in Coconut source)
    name, called, alias = "select date", "select DATE('2000-01-01')", "select a date"  #303 (line in Coconut source)
    assert [[works(d, sql) for sql in (name, called, alias)] for d in (  #304 (line in Coconut source)
        ansi2011, without, as_name, as_function  #305 (line in Coconut source)
        )] == [  #306 (line in Coconut source)
        [False, False, False],  #307 (line in Coconut source)
        [True, True, True],  #308 (line in Coconut source)
        [True, False, False],  #309 (line in Coconut source)
        [False, True, False]]  #310 (line in Coconut source)
    limit = "select a from t limit 3"  #312 (line in Coconut source)
    assert [works(d, limit) for d in (ansi2011, mysql, postgres)] == [False, True, True]  #313 (line in Coconut source)
    assert works(sqlserver, "select convert(int, a, 3), [b c], @d from e")  #314 (line in Coconut source)
    sqlite = ansi2011._replace(  #315 (line in Coconut source)
        diAutoincrement=True,  #316 (line in Coconut source)
        diWithoutRowidTables=True,  #317 (line in Coconut source)
        diOptionalColumnTypes=True,  #318 (line in Coconut source)
        diNonCommaSeparatedConstraints=True)  #319 (line in Coconut source)
    table = "create table t (a integer primary key autoincrement, b, unique (a) unique (b)) without rowid"  #321 (line in Coconut source)
    assert (isinstance)(parseStatement(ansi2011, "", nothing, table), Left)  #322 (line in Coconut source)
    created = parseStatement(sqlite, "", nothing, table)  #323 (line in Coconut source)
    assert (isinstance)(created, Right)  #324 (line in Coconut source)
    assert (  #325 (line in Coconut source)
        parseStatement(sqlite, "", nothing, prettyStatement(sqlite, created.x))  #326 (line in Coconut source)
        == created)  #327 (line in Coconut source)



@pytest.mark.parametrize(  #331 (line in Coconut source)
    "run, sql, message", [(  #332 (line in Coconut source)
            parseQueryExpr,  #335 (line in Coconut source)
            "\n\nselect\na\nfrom t\nwhere\n  something\norder by 1,2,3 where\n\n",  #336 (line in Coconut source)
            "8:16:\n  |\n8 | order by 1,2,3 where\n  |                ^^^^^\nunexpected where\n"), (  #337 (line in Coconut source)
            parseQueryExpr,  #340 (line in Coconut source)
            "\nselect\na\nfrom t\nwhere\n  something\norder by 1,2,3 $@\n\n",  #341 (line in Coconut source)
            "7:16:\n  |\n7 | order by 1,2,3 $@\n  |                ^\nunexpected $\n"), (  #342 (line in Coconut source)
            parseQueryExpr,  #345 (line in Coconut source)
            "select from t",  #346 (line in Coconut source)
            "1:8:\n  |\n1 | select from t\n  |        ^\nunexpected keyword from\nexpecting select item\n"), (  #347 (line in Coconut source)
            parseScalarExpr,  #350 (line in Coconut source)
            "(3",  #351 (line in Coconut source)
            "1:3:\n  |\n1 | (3\n  |   ^\nunexpected end of input\nexpecting )\n"),  #352 (line in Coconut source)
        (parseScalarExpr, '""', '1:2:\n  |\n1 | ""\n  |  ^\nempty identifier\n'), (  #354 (line in Coconut source)
            parseScalarExpr,  #356 (line in Coconut source)
            "a */",  #357 (line in Coconut source)
            "1:3:\n  |\n1 | a */\n  |   ^\ncomment end without comment start\n")])  #358 (line in Coconut source)
def test_errors(run, sql, message):  #362 (line in Coconut source)
    result = run(ansi2011, "", nothing, sql)  #363 (line in Coconut source)
    assert (isinstance)(result, Left)  #364 (line in Coconut source)
    assert prettyError(result.x) == message  #365 (line in Coconut source)



def test_error_positions():  #368 (line in Coconut source)
    """They're counted from where the text starts in its file."""  #369 (line in Coconut source)
    result = parseQueryExpr(ansi2011, "f.sql", Just((10, 3)), "select a\nfrom from")  #370 (line in Coconut source)
    assert str(result.x).startswith("f.sql:11:6:\n   |\n11 | from from\n")  #371 (line in Coconut source)
    first = parseQueryExpr(ansi2011, "f.sql", Just((10, 3)), "from")  #372 (line in Coconut source)
    assert str(first.x).startswith("f.sql:10:3:")  #373 (line in Coconut source)


# Tokens:



_NAMES = ["a", "_a", "test", "table", "Stuff"]  #379 (line in Coconut source)
_BLANKS = " \n\t"  #380 (line in Coconut source)

_ANSI_TOKENS: T.Dict[str, T.Any] = {  #382 (line in Coconut source)
    **{s: Symbol(s) for s in [*"+-^*/%~&|?<>[]=,;()", ">=", "<=", "!=", "<>", "||"]},  #383 (line in Coconut source)
    **{s: Identifier(nothing, s) for s in _NAMES},  #384 (line in Coconut source)
    **{f'"{s}"': Identifier(Just(('"', '"')), s) for s in [*_NAMES, 'a "" b']},  #385 (line in Coconut source)
    **{f'u&"{s}"': Identifier(Just(('u&"', '"')), s) for s in _NAMES},  #386 (line in Coconut source)
    **{f":{s}": PrefixedVariable(":", s) for s in _NAMES}, **{  #387 (line in Coconut source)
        f"'{s}'": SqlString("'", "'", s)  #389 (line in Coconut source)
        for s in ["string", "normal '' quote", "end ''", "\n"]},  #390 (line in Coconut source)
    **{f"{c}'test'": SqlString(c + "'", "'", "test") for c in [*"nNbBxX", "u&"]},  #392 (line in Coconut source)
    **{s: SqlNumber(s) for s in ["10", ".1", "5e3", "5e+3", "5e-3", "10.2", "10.2e7"]},  #393 (line in Coconut source)
    **{s: Whitespace(s) for s in [*_BLANKS, *(a + b for a in _BLANKS for b in _BLANKS)]},  #394 (line in Coconut source)
    **{s: LineComment(s) for s in ["--", "-- ", "-- a comment", "-- line com\n"]}, **{  #395 (line in Coconut source)
        s: BlockComment(s)  #397 (line in Coconut source)
        for s in ["/**/", "/* */", "/* a /* nested */ one */", "/* a *is/ comment */"]}}  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)

_POSTGRES_TOKENS: T.Dict[str, T.Any] = {  #402 (line in Coconut source)
    **{s: tok for s, tok in _ANSI_TOKENS.items() if s != "?"}, **{  #403 (line in Coconut source)
        s: Symbol(s)  #405 (line in Coconut source)
        for s in ["::", "..", ":=", ":", "?", "@>", "->>", "#-", "~*", "<->"]},  #406 (line in Coconut source)
    "$1": PositionalArg(1),  #408 (line in Coconut source)
    "E'\n'": SqlString("E'", "'", "\n"),  #409 (line in Coconut source)
    "e'this \\' quote'": SqlString("e'", "'", "this \\' quote"),  #410 (line in Coconut source)
    "$$ string $ 2 $$": SqlString("$$", "$$", " string $ 2 "),  #411 (line in Coconut source)
    "$a$ $$string 3$$ $a$": SqlString("$a$", "$a$", " $$string 3$$ ")}  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def lexed(d: T.Any, sql: str) -> T.Any:  #416 (line in Coconut source)
    return _coconut_tail_call_of(lexSQL)(d, False, "", nothing, sql)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexed)  #416 (line in Coconut source)


@pytest.mark.parametrize(  #419 (line in Coconut source)
    "d, table",  #420 (line in Coconut source)
    [(ansi2011, _ANSI_TOKENS), (postgres, _POSTGRES_TOKENS)],  #421 (line in Coconut source)
    ids=["ansi2011", "postgres"])  #422 (line in Coconut source)
def test_tokens(d, table):  #424 (line in Coconut source)
    assert [(s, lexed(d, s)) for s in table] == [  #425 (line in Coconut source)
        (s, Right([tok,])) for s, tok in table.items()]  #426 (line in Coconut source)
    pairs = [  #428 (line in Coconut source)
        (s1 + s2, [tok1, tok2])  #429 (line in Coconut source)
        for s1, tok1 in table.items()  #430 (line in Coconut source)
        for s2, tok2 in table.items()  #431 (line in Coconut source)
        if tokenListWillPrintAndLex(d, [tok1, tok2])]  #432 (line in Coconut source)
    # (some of them, since there are thousands)
    chosen = (list)(_coconut_iter_getitem(pairs, _coconut.slice(None, None, 7)))  #435 (line in Coconut source)
    assert len(chosen) > 300  #436 (line in Coconut source)
    assert [(s, toks) for s, toks in chosen if lexed(d, s) != Right(toks)] == []  #437 (line in Coconut source)
    assert all((prettyTokens(d, toks) == s for s, toks in pairs))  #438 (line in Coconut source)



def test_operators_before_comments():  #441 (line in Coconut source)
    assert lexed(postgres, "+/*<test*/") == Right(  #442 (line in Coconut source)
        [Symbol("+"), BlockComment("/*<test*/")])  #443 (line in Coconut source)
    assert lexed(postgres, "<=--<test") == Right([Symbol("<="), LineComment("--<test")])  #445 (line in Coconut source)
    assert lexed(postgres, "<=-") == Right([Symbol("<="), Symbol("-")])  #446 (line in Coconut source)
    assert lexed(postgres, "@-") == Right([Symbol("@-"),])  #447 (line in Coconut source)
    assert lexed(postgres, "1..2") == Right(  #448 (line in Coconut source)
        [SqlNumber("1"), Symbol(".."), SqlNumber("2")])  #449 (line in Coconut source)



def test_failing_tokens():  #453 (line in Coconut source)
    bad = ["*/", "|||", "12e3e4", "12e3.4", "12.4.5", "12.4e5e7", "'a", '"a', "/* a"]  #454 (line in Coconut source)
    assert [s for s in bad if (isinstance)(lexed(ansi2011, s), Right)] == []  #455 (line in Coconut source)
    postgres_only = [":::", "@*/", "-*/", "$a$ b"]  #456 (line in Coconut source)
    assert [s for s in postgres_only if (isinstance)(lexed(postgres, s), Right)] == []  #457 (line in Coconut source)



def test_other_tokens():  #460 (line in Coconut source)
    assert lexed(sqlserver, "@a #b [c d]") == Right([  #461 (line in Coconut source)
        PrefixedVariable("@", "a"),  #462 (line in Coconut source)
        Whitespace(" "),  #463 (line in Coconut source)
        PrefixedVariable("#", "b"),  #464 (line in Coconut source)
        Whitespace(" "),  #465 (line in Coconut source)
        Identifier(Just(("[", "]")), "c d")])  #466 (line in Coconut source)
    assert lexed(mysql, "`c d`") == Right([Identifier(Just(("`", "`")), "c d"),])  #468 (line in Coconut source)
    assert lexSQL(ansi2011, True, "", nothing, "a$b") == Right([  #469 (line in Coconut source)
        Identifier(nothing, "a"), InvalidToken("$")])  #470 (line in Coconut source)



def test_token_positions():  #474 (line in Coconut source)
    toks = lexSQLWithPositions(ansi2011, False, "f", Just((2, 5)), "ab\n c")  #475 (line in Coconut source)
    assert (isinstance)(toks, Right)  #476 (line in Coconut source)
    assert [  #477 (line in Coconut source)
        (tok.startPos, tok.endPos, tok.tokenLength, str(tok)) for tok in toks.x  #478 (line in Coconut source)
        ] == [  #479 (line in Coconut source)
        (SourcePos("f", 2, 5), SourcePos("f", 2, 7), 2, "ab"),  #480 (line in Coconut source)
        (SourcePos("f", 2, 7), SourcePos("f", 3, 2), 2, "\n "),  #481 (line in Coconut source)
        (SourcePos("f", 3, 2), SourcePos("f", 3, 3), 1, "c")]  #482 (line in Coconut source)
