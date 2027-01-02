#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3798086

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_dataframe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import pytest  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)
import prelude.DataFrame as D  #3 (line in Coconut source)
import prelude.DataFrame.Functions as F  #4 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.instances import instance  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Data.Aeson import encode  #10 (line in Coconut source)
from prelude.Data.Either import fromRight  #11 (line in Coconut source)
from prelude.Data.Either import isLeft  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #12 (line in Coconut source)
from prelude.Data.These import That  #13 (line in Coconut source)
from prelude.Data.These import These  #13 (line in Coconut source)
from prelude.Data.These import This  #13 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3d_U3d_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U2f_U3d_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3c_U3d_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3e_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3e_U3d_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U26_U26_U2e  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3d_U3d  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U2b  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U2d  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U2a  #14 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U2f  #14 (line in Coconut source)
from prelude.DataFrame.Operators import as_  #14 (line in Coconut source)
from prelude.System.Random import mkStdGen  #28 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #29 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #29 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #29 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #29 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #29 (line in Coconut source)
from prelude.tests.dataframe_examples import CASES  #30 (line in Coconut source)
from prelude.tests.dataframe_examples import Raises  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #31 (line in Coconut source)


LADDER = """if a .>. 1.0
    "x"
else if b .>. 2.0
    "y"
else
    "z\""""  #39 (line in Coconut source)


# CSV:


@pytest.mark.parametrize("name,options,content,expected", CASES)  #45 (line in Coconut source)
def test_csv(name, options, content, expected):  #46 (line in Coconut source)
    if (isinstance)(expected, Raises):  #47 (line in Coconut source)
        assert expected.text in str(raised(lambda: D.decodeSeparated(options, content)))  #48 (line in Coconut source)
    else:  #49 (line in Coconut source)
        df = D.decodeSeparated(options, content)  #50 (line in Coconut source)
        assert [(key, D.getColumn(key, df)) for key, _ in expected.columns] == [  #51 (line in Coconut source)
            (key, Just(column)) for key, column in expected.columns]  #52 (line in Coconut source)
        assert D.dimensions(df) == expected.size  #54 (line in Coconut source)


# Showing expressions:



a, b, c = (F.double(x) for x in ("a", "b", "c"))  #60 (line in Coconut source)


@pytest.mark.parametrize("width,expr,expected", [(  #63 (line in Coconut source)
        80, F.ifThenElse((_coconut_op_U2e_U3e_U3d_U2e)(F.double("x"), 0.0), F.lit("pos"), F.lit("neg")),  #65 (line in Coconut source)
        """if x .>=. 0.0\n    "pos"\nelse\n    "neg\""""), (  #66 (line in Coconut source)
        80, F.ifThenElse((_coconut_op_U2e_U3e_U2e)(a, 1.0), F.lit("x"), F.ifThenElse((_coconut_op_U2e_U3e_U2e)(b, 2.0), "y", "z")),  #69 (line in Coconut source)
        LADDER), (  #70 (line in Coconut source)
        80, F.caseWhen((_coconut_op_U2e_U3e_U2e)(a, 1.0), F.lit("x"), F.caseWhen((_coconut_op_U2e_U3e_U2e)(b, 2.0), "y", F.orElse("z"))),  #73 (line in Coconut source)
        LADDER),  #74 (line in Coconut source)
    (80, (a + b) * c, "(a + b) * c"),  #76 (line in Coconut source)
    (80, a + b * c, "a + b * c"),  #77 (line in Coconut source)
    (80, a - b - c, "a - b - c"), (  #78 (line in Coconut source)
        80,  #80 (line in Coconut source)
        F.double("alpha") + F.double("beta") + F.double("gamma"),  #81 (line in Coconut source)
        "alpha + beta + gamma"), (  #82 (line in Coconut source)
        12, F.double("alpha") + F.double("beta") + F.double("gamma"),  #85 (line in Coconut source)
        "alpha\n  + beta\n  + gamma"),  #86 (line in Coconut source)
    (80, (_coconut_op_U2e_U26_U26_U2e)(((_coconut_op_U2e_U3e_U3d_U2e)((a + b), c)), ((_coconut_op_U2e_U3e_U2e)(a, b))), "a + b .>=. c .&&. a .>. b"), (  #88 (line in Coconut source)
        16, (_coconut_op_U2e_U26_U26_U2e)(((_coconut_op_U2e_U3e_U3d_U2e)((a + b + c), 0.0)), ((_coconut_op_U2e_U3e_U2e)(a, b))),  #90 (line in Coconut source)
        "(a + b + c\n  .>=. 0.0)\n  .&&. a .>. b")])  #91 (line in Coconut source)
def test_pretty_print(width, expr, expected):  #94 (line in Coconut source)
    assert D.prettyPrintWidth(width, expr) == expected  #95 (line in Coconut source)


# Joins:



@_coconut_tco  #101 (line in Coconut source)
def _sorted(name: str, df: D.DataFrame) -> D.DataFrame:  #101 (line in Coconut source)
    return _coconut_tail_call_of(D.sortBy)(  #101 (line in Coconut source)
        [D.Asc(F.col(name)),], df)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #101 (line in Coconut source)


df1 = D.fromColumns({  #106 (line in Coconut source)
    "key": ["K0", "K1", "K2", "K3", "K4", "K5"],  #107 (line in Coconut source)
    "A": ["A0", "A1", "A2", "A3", "A4", "A5"]})  #108 (line in Coconut source)
df2 = D.fromColumns({"key": ["K0", "K1", "K2"], "B": ["B0", "B1", "B2"]})  #110 (line in Coconut source)


def test_joins():  #113 (line in Coconut source)
    assert _sorted("key", D.innerJoin(["key",], df1, df2)) == D.fromColumns({  #114 (line in Coconut source)
        "key": ["K0", "K1", "K2"], "A": ["A0", "A1", "A2"], "B": ["B0", "B1", "B2"]})  #115 (line in Coconut source)
    assert _sorted("key", D.leftJoin(["key",], df1, df2)) == D.fromColumns({  #117 (line in Coconut source)
        "key": ["K0", "K1", "K2", "K3", "K4", "K5"],  #118 (line in Coconut source)
        "A": ["A0", "A1", "A2", "A3", "A4", "A5"],  #119 (line in Coconut source)
        "B": [Just("B0"), Just("B1"), Just("B2")]})  #120 (line in Coconut source)
    assert _sorted("key", D.rightJoin(["key",], df1, df2)) == D.fromColumns({  #122 (line in Coconut source)
        "key": ["K0", "K1", "K2"],  #123 (line in Coconut source)
        "A": [Just("A0"), Just("A1"), Just("A2")],  #124 (line in Coconut source)
        "B": ["B0", "B1", "B2"]})  #125 (line in Coconut source)
    optional = D.fromColumns({"key": ["K0", "K1"], "C": [Just(10), Just(11)]})  #127 (line in Coconut source)
    assert _sorted("key", D.leftJoin(["key",], df1, optional)) == D.fromColumns({  #128 (line in Coconut source)
        "key": ["K0", "K1", "K2", "K3", "K4", "K5"],  #129 (line in Coconut source)
        "A": ["A0", "A1", "A2", "A3", "A4", "A5"],  #130 (line in Coconut source)
        "C": [Just(10), Just(11), nothing, nothing, nothing, nothing]})  #131 (line in Coconut source)



def test_full_outer_joins():  #135 (line in Coconut source)
    staff = D.fromRows(["Name", "Role"], [  #136 (line in Coconut source)
        ["Kelly", "Director of HR"], ["Sally", "Course liasion"], ["James", "Grader"]])  #137 (line in Coconut source)
    students = D.fromRows(["Name", "School"], [  #139 (line in Coconut source)
        ["James", "Business"], ["Mike", "Law"], ["Sally", "Engineering"]])  #140 (line in Coconut source)
    assert _sorted("Name", D.fullOuterJoin(["Name",], students, staff)) == D.fromColumns({  #142 (line in Coconut source)
        "Name": ["James", "Kelly", "Mike", "Sally"],  #143 (line in Coconut source)
        "Role": [  #144 (line in Coconut source)
            Just("Grader"),  #145 (line in Coconut source)
            Just("Director of HR"),  #146 (line in Coconut source)
            nothing,  #147 (line in Coconut source)
            Just("Course liasion")],  #148 (line in Coconut source)
        "School": [Just("Business"), nothing, Just("Law"), Just("Engineering")]})  #150 (line in Coconut source)
    orders = D.fromColumns({"customer": [1, 2, 4], "amount": [250.0, 80.0, 125.0]})  #152 (line in Coconut source)
    customers = D.fromColumns({"customer": [1, 2, 3], "name": ["Ada", "Lin", "Grace"]})  #153 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        _sorted("customer", D.fullOuterJoin(["customer",], orders, customers))  #155 (line in Coconut source)
        == D.fromColumns({  #156 (line in Coconut source)
            "customer": [1, 2, 3, 4],  #157 (line in Coconut source)
            "amount": [Just(250.0), Just(80.0), nothing, Just(125.0)],  #158 (line in Coconut source)
            "name": [Just("Ada"), Just("Lin"), Just("Grace"), nothing]}))  #159 (line in Coconut source)



dfL = D.fromColumns({  #164 (line in Coconut source)
    "key": ["K0", "K1", "K2"], "X": ["LX0", "LX1", "LX2"], "Lonly": ["L0", "L1", "L2"]})  #165 (line in Coconut source)
dfR = D.fromColumns({  #167 (line in Coconut source)
    "key": ["K0", "K1", "K3"], "X": ["RX0", "RX1", "RX3"], "Ronly": [10, 11, 13]})  #168 (line in Coconut source)


def _values(name: str, df: D.DataFrame) -> _coconut.typing.Sequence[T.Any]:  #172 (line in Coconut source)
    return D.unsafeGetColumn(name, df, "test").values  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #172 (line in Coconut source)


def test_joins_where_columns_have_the_same_name():  #176 (line in Coconut source)
    inner = _sorted("key", D.innerJoin(["key",], dfL, dfR))  #177 (line in Coconut source)
    assert _values("X", inner) == (These("LX0", "RX0"), These("LX1", "RX1"))  #178 (line in Coconut source)
    assert (_values("Lonly", inner), _values("Ronly", inner)) == (("L0", "L1"), (10, 11))  #179 (line in Coconut source)
    left = _sorted("key", D.leftJoin(["key",], dfL, dfR))  #180 (line in Coconut source)
    assert _values("X", left) == (These("LX0", "RX0"), These("LX1", "RX1"), This("LX2"))  #181 (line in Coconut source)
    assert _values("Ronly", left) == (Just(10), Just(11), nothing)  #182 (line in Coconut source)
    right = _sorted("key", D.rightJoin(["key",], dfL, dfR))  #183 (line in Coconut source)
    assert _values("X", right) == (These("RX0", "LX0"), These("RX1", "LX1"), This("RX3"))  #184 (line in Coconut source)
    assert _values("Lonly", right) == (Just("L0"), Just("L1"), nothing)  #185 (line in Coconut source)
    outer = _sorted("key", D.fullOuterJoin(["key",], dfL, dfR))  #186 (line in Coconut source)
    assert _values("key", outer) == ("K0", "K1", "K2", "K3")  #187 (line in Coconut source)
    assert _values("Lonly", outer) == (Just("L0"), Just("L1"), Just("L2"), nothing)  #188 (line in Coconut source)
    assert _values("Ronly", outer) == (Just(10), Just(11), nothing, Just(13))  #189 (line in Coconut source)
    assert _values("X", outer) == (  #190 (line in Coconut source)
        These("LX0", "RX0"), These("LX1", "RX1"), This("LX2"), That("RX3"))  #191 (line in Coconut source)



@pytest.mark.parametrize("join", [  #195 (line in Coconut source)
    D.innerJoin, D.leftJoin, D.rightJoin, D.fullOuterJoin])  #196 (line in Coconut source)
def test_joins_by_missing_columns(join):  #198 (line in Coconut source)
    message = str(raised(lambda: join(["Cats",], df1, df2)))  #199 (line in Coconut source)
    assert "Column not found" in message and "Cats" in message  #200 (line in Coconut source)
    both = str(raised(lambda: join(["Animals", "Cats"], df1, df2)))  #201 (line in Coconut source)
    assert "Columns not found" in both and "Animals" in both and "Cats" in both  #202 (line in Coconut source)
    near = D.fromColumns({"hello": ["H",], "world": ["W",]})  #203 (line in Coconut source)
    assert 'Did you mean ["hello", "world"]?' in str(  #204 (line in Coconut source)
        raised(lambda: join(["helo", "wrld"], near, near)))  #205 (line in Coconut source)



def test_sizes_of_joins():  #209 (line in Coconut source)
    no1, no2 = (D.take(0, df) for df in (df1, df2))  #210 (line in Coconut source)
    assert D.nRows(D.innerJoin(["key",], no1, no2)) == 0  #211 (line in Coconut source)
    assert D.nRows(D.innerJoin(["key",], no1, df2)) == 0  #212 (line in Coconut source)
    assert D.nRows(D.innerJoin(["key",], df1, no2)) == 0  #213 (line in Coconut source)
    assert D.nRows(D.leftJoin(["key",], df1, no2)) == 6  #214 (line in Coconut source)
    many1 = D.fromColumns({"key": ["K0", "K1", "K1"], "A": ["A0", "A1", "A2"]})  #215 (line in Coconut source)
    many2 = D.fromColumns({"key": ["K0", "K1", "K1"], "B": ["B0", "B1", "B2"]})  #216 (line in Coconut source)
    assert D.nRows(D.innerJoin(["key",], many1, many2)) == 5  #217 (line in Coconut source)
    assert D.nRows(D.leftJoin(["key",], many1, many2)) == 5  #218 (line in Coconut source)
    big1 = D.fromColumns({"key": range(10000), "la": range(0, 20000, 2)})  #219 (line in Coconut source)
    big2 = D.fromColumns({"key": range(5000, 15000), "rb": range(15000, 45000, 3)})  #220 (line in Coconut source)
    assert D.nRows(D.innerJoin(["key",], big1, big2)) == 5000  #221 (line in Coconut source)
    assert D.nRows(D.leftJoin(["key",], big1, big2)) == 10000  #222 (line in Coconut source)
    assert D.nRows(D.fullOuterJoin(["key",], big1, big2)) == 15000  #223 (line in Coconut source)


# Groups:



numbers = D.fromColumns({  #229 (line in Coconut source)
    "test1": [1, 1, 1, 2, 2, 2, 3, 3, 3, 1, 1, 1],  #230 (line in Coconut source)
    "test2": range(12, 0, -1),  #231 (line in Coconut source)
    "test3": range(1, 13),  #232 (line in Coconut source)
    "test4": "abcdefghijkl"})  #233 (line in Coconut source)


@pytest.mark.parametrize("expr,expected", [  #237 (line in Coconut source)
    (F.count(F.int("test2")), [6, 3, 3]),  #238 (line in Coconut source)
    (F.countAll, [6, 3, 3]),  #239 (line in Coconut source)
    (F.mean(F.int("test2")), [6.5, 8.0, 5.0]),  #240 (line in Coconut source)
    (F.mean(F.lift(float, F.int("test2"))), [6.5, 8.0, 5.0]),  #241 (line in Coconut source)
    (F.mean(F.int("test2") + F.int("test2")), [13.0, 16.0, 10.0]),  #242 (line in Coconut source)
    (F.maximum(F.lift(float, F.int("test2"))), [12.0, 9.0, 6.0]),  #243 (line in Coconut source)
    (F.maximum(F.int("test2") + F.int("test2")), [24, 18, 12])])  #244 (line in Coconut source)
def test_aggregate(expr, expected):  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        (D.sortBy)([D.Asc(F.int("test1")),],  #251 (line in Coconut source)
        (D.aggregate)([(as_)(expr, "result"),],  #250 (line in Coconut source)
        (D.groupBy)(["test1",], numbers)))  #249 (line in Coconut source)
        ) == D.fromColumns({"test1": [1, 2, 3], "result": expected})  #252 (line in Coconut source)



def test_aggregate_of_no_rows():  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        (D.aggregate)([(as_)(F.sum(F.int("test2")), "sum(test2)"),],  #260 (line in Coconut source)
        (D.groupBy)(["test1",],  #259 (line in Coconut source)
        (D.drop)(12, numbers)))  #258 (line in Coconut source)
        ) == D.fromColumns({"test1": D.fromList([], int), "sum(test2)": D.fromList([], int)})  #261 (line in Coconut source)



def test_groups():  #264 (line in Coconut source)
    assert "test0" in str(raised(lambda: D.groupBy(["test0",], numbers)))  #265 (line in Coconut source)
    df = D.fromColumns({  #266 (line in Coconut source)
        "k1": [i % 5 for i in range(200)],  #267 (line in Coconut source)
        "k2": [(i * 7) % 3 for i in range(200)],  #268 (line in Coconut source)
        "v": range(200)})  #269 (line in Coconut source)
    groups = D.groupBy(["k1", "k2"], df).rowsOfGroups  #271 (line in Coconut source)
    assert sorted((i for rows in groups for i in rows)) == list(range(200))  #272 (line in Coconut source)
    keys = [{(i % 5, (i * 7) % 3) for i in rows} for rows in groups]  #273 (line in Coconut source)
    assert all((len(key) == 1 for key in keys))  #274 (line in Coconut source)
    assert len({*flatten(keys)}) == len(groups) == 15  #275 (line in Coconut source)
    with_missing = D.fromColumns({  #276 (line in Coconut source)
        "key": [Just(1), Just(1), Just(2), nothing, nothing], "val": [10, 20, 30, 40, 50]})  #277 (line in Coconut source)
    assert (  #279 (line in Coconut source)
        (D.nRows)(  #283 (line in Coconut source)
        (D.aggregate)([(as_)(F.count(F.int("val")), "val"),],  #282 (line in Coconut source)
        (D.groupBy)(["key",], with_missing)))  #281 (line in Coconut source)
        ) == 3  #284 (line in Coconut source)



def test_distinct():  #287 (line in Coconut source)
    assert D.nRows(D.distinct(D.fromColumns({  #288 (line in Coconut source)
        "x": [1, 1, 2, 2, 3], "y": [10, 10, 20, 20, 30]  #289 (line in Coconut source)
        }))) == 3  #290 (line in Coconut source)
    assert D.nRows(D.distinct(D.fromColumns({"x": [1, 2, 3], "y": [10, 20, 30]}))) == 3  #291 (line in Coconut source)
    assert D.nRows(D.distinct(D.fromColumns({"x": [42, 42, 42, 42]}))) == 1  #292 (line in Coconut source)


# Sorting:



compound = D.fromColumns({"a": [3, 1, 4, 1, 5], "b": [10, 40, 20, 30, 50]})  #298 (line in Coconut source)


@pytest.mark.parametrize("orders,expected", [  #301 (line in Coconut source)
    ([D.Asc(F.int("a") + F.int("b")),], ([3, 4, 1, 1, 5], [10, 20, 30, 40, 50])),  #302 (line in Coconut source)
    ([D.Desc(F.int("b") - F.int("a")),], ([5, 1, 1, 4, 3], [50, 40, 30, 20, 10])), (  #303 (line in Coconut source)
        [D.Asc(F.int("a") * 2), D.Desc(F.int("b"))],  #305 (line in Coconut source)
        ([1, 1, 3, 4, 5], [40, 30, 10, 20, 50]))])  #306 (line in Coconut source)
def test_sort_by_expressions(orders, expected):  #309 (line in Coconut source)
    assert D.sortBy(orders, compound) == D.fromColumns(dict(zip("ab", expected)))  #310 (line in Coconut source)



@pytest.mark.parametrize("orders,expected", [  #313 (line in Coconut source)
    ([D.Asc(F.maybeInt("a")),], [1, 2, 3, 0]),  #314 (line in Coconut source)
    ([D.Desc(F.maybeInt("a")),], [0, 3, 2, 1]),  #315 (line in Coconut source)
    ([D.Asc(F.maybeText("t")),], [2, 1, 3, 0])])  #316 (line in Coconut source)
def test_sort_with_missing(orders, expected):  #318 (line in Coconut source)
    df = D.fromColumns({  #319 (line in Coconut source)
        "a": [Just(3), nothing, Just(1), Just(2)],  #320 (line in Coconut source)
        "t": [Just("c"), Just("a"), nothing, Just("b")],  #321 (line in Coconut source)
        "i": range(4)})  #322 (line in Coconut source)
    assert list(D.columnAsList(F.int("i"), D.sortBy(orders, df))) == expected  #324 (line in Coconut source)
    assert list(D.columnAsList(F.int("i"), D.topBy(0, 2, orders, df))) == expected[:2]  #325 (line in Coconut source)



def test_sort():  #328 (line in Coconut source)
    twice = D.fromColumns({  #329 (line in Coconut source)
        "test1": [0,] * 10 + [1,] * 10, "test2": [*range(1, 11), *range(1, 11)]})  #330 (line in Coconut source)
    assert D.sortBy([D.Asc(F.int("test1")), D.Asc(F.int("test2"))], twice) == twice  #332 (line in Coconut source)
    assert D.sortBy([D.Asc(F.int("test1")), D.Desc(F.int("test2"))], twice) == D.fromColumns({  #333 (line in Coconut source)
        "test1": [0,] * 10 + [1,] * 10, "test2": [*range(10, 0, -1), *range(10, 0, -1)]})  #334 (line in Coconut source)
    assert "test0" in str(raised(lambda: D.sortBy([D.Asc(F.int("test0")),], twice)))  #336 (line in Coconut source)
    assert "nope" in str(  #337 (line in Coconut source)
        raised(lambda: D.sortBy([D.Asc(F.int("nope") + F.int("a")),], compound)))  #338 (line in Coconut source)
    assert raised(lambda: D.sortBy([D.Asc(F.double("a")),], compound)) is not None  #340 (line in Coconut source)



many_rows = D.fromColumns({  #343 (line in Coconut source)
    "n": [(i * 7919) % 97 for i in range(1000)],  #344 (line in Coconut source)
    "d": [(i * 31) % 13 / 4 for i in range(1000)],  #345 (line in Coconut source)
    "t": [str((i * 131) % 53) for i in range(1000)],  #346 (line in Coconut source)
    "id": range(1000)})  #347 (line in Coconut source)


@pytest.mark.parametrize("orders", [  #351 (line in Coconut source)
    [D.Asc(F.int("n")),],  #352 (line in Coconut source)
    [D.Desc(F.int("n")),],  #353 (line in Coconut source)
    [D.Asc(F.text("t")),],  #354 (line in Coconut source)
    [D.Desc(F.double("d")), D.Asc(F.text("t"))],  #355 (line in Coconut source)
    [D.Asc(F.int("n") * 3 - F.int("id")),]])  #356 (line in Coconut source)
def test_top_by(orders):  #358 (line in Coconut source)
    windows = [  #359 (line in Coconut source)
        (0, 1), (0, 10), (5, 10), (990, 10), (995, 20), (0, 1000), (0, 2000), (0, 0)]  #360 (line in Coconut source)
    wanted = D.sortBy(orders, many_rows)  #362 (line in Coconut source)
    assert [D.topBy(at, n, orders, many_rows) for at, n in windows] == [  #363 (line in Coconut source)
        D.range((at, at + n), wanted) for at, n in windows]  #364 (line in Coconut source)


# Parts of data frames:



def test_filter():  #371 (line in Coconut source)
    assert "test0" in str(raised(lambda: D.filter((_coconut_op_U2e_U3d_U3d_U2e)(F.int("test0"), 0), numbers)))  #372 (line in Coconut source)
    assert "test0" in str(  #373 (line in Coconut source)
        raised(lambda: D.filterBy((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), F.int("test0"), numbers)))  #374 (line in Coconut source)
    assert "Type" in str(raised(lambda: D.filter((_coconut_op_U2e_U3d_U3d_U2e)(F.text("test1"), "x"), numbers)))  #376 (line in Coconut source)
    assert D.dimensions(D.filterBy((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ())), F.int("test1"), numbers)) == (0, 4)  #377 (line in Coconut source)
    assert D.dimensions(D.filterBy(const(True), F.int("test1"), numbers)) == (12, 4)  #378 (line in Coconut source)
    assert D.filterJust(  #379 (line in Coconut source)
        "test", D.fromColumns({"test": [Just(1), nothing] * 5})  #380 (line in Coconut source)
        ) == D.fromColumns({"test": [1,] * 5})  #381 (line in Coconut source)



@instance(D.DataFrame)  #384 (line in Coconut source)
class ArbitraryDataFrame():  #385 (line in Coconut source)
    """Data frames of a few kinds of columns, for properties."""  #386 (line in Coconut source)
    @classmethod  #387 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def __arbitrary__(cls) -> T.Any:  #388 (line in Coconut source)
        return _coconut_tail_call_of(_frames)()  #388 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Sequence[T.Any]:  #390 (line in Coconut source)
        return ()  #390 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #390 (line in Coconut source)

@do  #393 (line in Coconut source)
@_coconut_lazy_annotated  #394 (line in Coconut source)
async def _frames() -> Gen[D.DataFrame]:  #394 (line in Coconut source)
    n = await choose((0, 12))  #395 (line in Coconut source)
    ints = await vectorOf(n, arbitrary(int))  #396 (line in Coconut source)
    dbls = await vectorOf(n, arbitrary(float))  #397 (line in Coconut source)
    txts = await vectorOf(n, arbitrary(str))  #398 (line in Coconut source)
    bools = await vectorOf(n, arbitrary(bool))  #399 (line in Coconut source)
    maybes = await vectorOf(n, arbitrary(Maybe[int]))  #400 (line in Coconut source)
    return pure(D.fromColumns({  #401 (line in Coconut source)
        "i": D.fromList(ints, int),  #402 (line in Coconut source)
        "d": D.fromList(dbls, float),  #403 (line in Coconut source)
        "t": D.fromList(txts, str),  #404 (line in Coconut source)
        "b": D.fromList(bools, bool),  #405 (line in Coconut source)
        "m": D.fromList(maybes, Maybe[int])}))  #406 (line in Coconut source)



def _subset_laws(df: D.DataFrame, lo: int, hi: int) -> bool:  #410 (line in Coconut source)
    n, m = D.dimensions(df)  #411 (line in Coconut source)
    start = min(max(lo, 0), n)  #412 (line in Coconut source)
    sampled = D.sample(mkStdGen(42), 0.0, df)  #413 (line in Coconut source)
    return all([  #414 (line in Coconut source)
        D.drop(0, df) == df,  #415 (line in Coconut source)
        D.nRows(D.take(0, df)) == 0,  #416 (line in Coconut source)
        D.take(n, df) == df,  #417 (line in Coconut source)
        D.nRows(D.drop(n, df)) == 0,  #418 (line in Coconut source)
        D.nRows(D.takeLast(0, df)) == 0,  #419 (line in Coconut source)
        D.dropLast(0, df) == df,  #420 (line in Coconut source)
        D.takeLast(n, df) == df,  #421 (line in Coconut source)
        D.nRows(D.dropLast(n, df)) == 0,  #422 (line in Coconut source)
        D.nRows(D.range((5, 5), df)) == 0,  #423 (line in Coconut source)
        D.range((0, n), df) == df,  #424 (line in Coconut source)
        D.nRows(D.range((lo, hi), df)) == min(max(hi, start), n) - start,  #425 (line in Coconut source)
        D.select(D.columnNames(df), df) == df,  #426 (line in Coconut source)
        D.dimensions(D.select([], df)) == (0, 0),  #427 (line in Coconut source)
        D.exclude([], df) == df,  #428 (line in Coconut source)
        D.nColumns(D.exclude(D.columnNames(df), df)) == 0,  #429 (line in Coconut source)
        D.cube((n + 100, m + 100), df) == df,  #430 (line in Coconut source)
        D.nRows(sampled) == 0])  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subset_laws)  #410 (line in Coconut source)


def test_laws_of_subsets():  #435 (line in Coconut source)
    assertProperty(_subset_laws)  #436 (line in Coconut source)



def _turns_back(df: D.DataFrame) -> bool:  #439 (line in Coconut source)
    return D.nRows(df) == 0 or D.transpose(D.transpose(df)) == df  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turns_back)  #439 (line in Coconut source)


def test_transpose_twice():  #443 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def _coconut_lambda_0(df: D.DataFrame) -> bool:  #445 (line in Coconut source)
        return _coconut_tail_call_of(_turns_back)(D.exclude(["m",], df))  #445 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #444 (line in Coconut source)
        lambda: {"D": lambda: D, "bool": lambda: bool})  #445 (line in Coconut source)



    assertProperty(  #444 (line in Coconut source)
        (_coconut_lambda_0))  #445 (line in Coconut source)



def test_stratified():  #449 (line in Coconut source)
    strata = D.fromColumns({"label": ["A",] * 100 + ["B",] * 50, "val": range(150)})  #450 (line in Coconut source)
    assert D.nRows(D.stratifiedSample(mkStdGen(42), 1.0, F.text("label"), strata)) == 150  #451 (line in Coconut source)
    train, validation = D.stratifiedSplit(mkStdGen(42), 0.8, F.text("label"), strata)  #452 (line in Coconut source)
    assert D.nRows(train) + D.nRows(validation) == 150  #453 (line in Coconut source)
    shares = [  #454 (line in Coconut source)
        D.nRows(D.filter((_coconut_op_U2e_U3d_U3d_U2e)(F.text("label"), "A"), df)) / D.nRows(df)  #455 (line in Coconut source)
        for df in (train, validation)]  #456 (line in Coconut source)
    assert all((abs(share - 2 / 3) < 0.05 for share in shares))  #458 (line in Coconut source)
    tiny = D.fromColumns({"label": ["A",] * 5 + ["B",], "val": range(6)})  #459 (line in Coconut source)
    parts = D.stratifiedSplit(mkStdGen(7), 0.8, F.text("label"), tiny)  #460 (line in Coconut source)
    assert sum(map(D.nRows, parts)) == 6  #461 (line in Coconut source)



def test_set_operations():  #464 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def frame(ns, letters):  #465 (line in Coconut source)
        return _coconut_tail_call_of(D.fromColumns)({  #465 (line in Coconut source)
            "A": D.fromList(ns, int), "B": D.fromList(list(letters), str)})  #466 (line in Coconut source)


    one, two = frame([1, 2, 3, 3], "abcc"), frame([3, 4], "cd")  #469 (line in Coconut source)
    none = frame([], "")  #470 (line in Coconut source)
    assert _sorted("A", D.union(one, two)) == frame([1, 2, 3, 4], "abcd")  #471 (line in Coconut source)
    assert _sorted("A", D.intersect(one, two)) == frame([3,], "c")  #472 (line in Coconut source)
    assert _sorted("A", D.difference(one, two)) == frame([1, 2], "ab")  #473 (line in Coconut source)
    assert _sorted("A", D.difference(two, one)) == frame([4,], "d")  #474 (line in Coconut source)
    assert _sorted("A", D.symmetricDifference(one, two)) == frame([1, 2, 4], "abd")  #475 (line in Coconut source)
    assert D.intersect(one, none) == none  #476 (line in Coconut source)
    assert _sorted("A", D.difference(one, none)) == frame([1, 2, 3], "abc")  #477 (line in Coconut source)


# Reshaping:



def test_explode():  #483 (line in Coconut source)
    df = D.fromColumns({"id": [1, 2, 3], "tags": [["a", "b"], [], ["c",]]})  #484 (line in Coconut source)
    found = D.explode(F.col("tags"), df)  #485 (line in Coconut source)
    assert _values("id", found) == (1, 1, 2, 3)  #486 (line in Coconut source)
    assert _values("tags", found) == (Just("a"), Just("b"), nothing, Just("c"))  #487 (line in Coconut source)
    maybes = D.fromColumns(  #488 (line in Coconut source)
        {"id": [1, 2, 3], "nums": [Just([10, 20]), nothing, Just([])]})  #489 (line in Coconut source)
    found2 = D.explode(F.col("nums"), maybes)  #491 (line in Coconut source)
    assert _values("id", found2) == (1, 1, 2, 3)  #492 (line in Coconut source)
    assert _values("nums", found2) == (Just(10), Just(20), nothing, nothing)  #493 (line in Coconut source)
    assert D.nRows(D.explode(F.col("tags"), D.take(0, df))) == 0  #494 (line in Coconut source)
    assert D.unnest(F.col("tags"), df) == found  #495 (line in Coconut source)



def test_flatten():  #498 (line in Coconut source)
    df = D.fromColumns({"nested": [[[1, 2], [3,]], [[],], [[4,],]]})  #499 (line in Coconut source)
    flat = D.derive("flat", F.flatten(F.col("nested")), df)  #500 (line in Coconut source)
    assert [list(x) for x in _values("flat", flat)] == [[1, 2, 3], [], [4,]]  #501 (line in Coconut source)
    assert [list(x) for x in _values("nested", D.flatten(F.col("nested"), df))] == [  #502 (line in Coconut source)
        [1, 2, 3], [], [4,]]  #503 (line in Coconut source)



def test_unnest():  #507 (line in Coconut source)
    maps = D.fromColumns(  #508 (line in Coconut source)
        {"id": [10, 20], "meta": [_coconut_frozendict({"a": 1, "b": 2}), _coconut_frozendict({"b": 3, "c": 4})]})  #509 (line in Coconut source)
    found = D.unnest(F.col("meta"), maps)  #511 (line in Coconut source)
    assert D.columnNames(found) == ["id", "a", "b", "c"]  #512 (line in Coconut source)
    assert [_values(x, found) for x in "abc"] == [  #513 (line in Coconut source)
        (Just(1), nothing), (Just(2), Just(3)), (nothing, Just(4))]  #514 (line in Coconut source)
    clash = D.unnest(  #516 (line in Coconut source)
        F.col("meta"), D.fromColumns({"id": [1,], "meta": [_coconut_frozendict({"id": 99, "x": 1}),]}))  #517 (line in Coconut source)
    assert D.columnNames(clash) == ["id", "meta.id", "x"]  #519 (line in Coconut source)
    assert (_values("id", clash), _values("meta.id", clash)) == ((1,), (Just(99),))  #520 (line in Coconut source)
    frames = D.fromColumns({  #521 (line in Coconut source)
        "group": [10, 20, 30],  #522 (line in Coconut source)
        "nested": [  #523 (line in Coconut source)
            D.fromColumns({"k": ["x", "y"], "v": [1, 2]}),  #524 (line in Coconut source)
            D.empty,  #525 (line in Coconut source)
            D.fromColumns({"k": ["z",], "v": [3,]})]})  #526 (line in Coconut source)
    rows = D.unnest(F.col("nested"), frames)  #529 (line in Coconut source)
    assert D.columnNames(rows) == ["group", "k", "v"]  #530 (line in Coconut source)
    assert _values("group", rows) == (10, 10, 20, 30)  #531 (line in Coconut source)
    assert _values("k", rows) == (Just("x"), Just("y"), nothing, Just("z"))  #532 (line in Coconut source)
    assert _values("v", rows) == (Just(1), Just(2), nothing, Just(3))  #533 (line in Coconut source)



def test_transpose():  #536 (line in Coconut source)
    df = D.fromColumns({"a": [1, 2, 3], "b": [4, 5, 6]})  #537 (line in Coconut source)
    turned = D.transpose(df)  #538 (line in Coconut source)
    assert D.columnNames(turned) == ["column", "0", "1", "2"]  #539 (line in Coconut source)
    assert (_values("column", turned), _values("0", turned)) == (("a", "b"), (1, 4))  #540 (line in Coconut source)
    assert D.transpose(turned) == df  #541 (line in Coconut source)
    mixed = D.fromColumns({  #542 (line in Coconut source)
        "id": [1, 2], "name": ["alice", "bob"], "score": [Just(9.5), nothing]})  #543 (line in Coconut source)
    assert D.transpose(D.transpose(mixed)) == mixed  #545 (line in Coconut source)
    labelled = D.fromColumns({"column": ["r0", "r1"], "x": [1, 2], "y": [3, 4]})  #546 (line in Coconut source)
    assert D.columnNames(D.transpose(labelled)) == ["column", "r0", "r1"]  #547 (line in Coconut source)
    assert D.transpose(D.transpose(labelled)) == labelled  #548 (line in Coconut source)
    assert D.transpose(D.empty) == D.empty  #549 (line in Coconut source)


# Windows (from sumsar.net's post on pandas):



purchases = D.fromColumns({  #555 (line in Coconut source)
    "country": ["US",] * 3 + ["UK",] * 3 + ["France",] * 3,  #556 (line in Coconut source)
    "amount": [100.0, 200.0, 5000.0, 50.0, 60.0, 800.0, 30.0, 40.0, 35.0],  #557 (line in Coconut source)
    "discount": [5.0, 10.0, 0.0, 2.0, 3.0, 0.0, 1.0, 2.0, 1.0]})  #558 (line in Coconut source)
amount, discount = F.double("amount"), F.double("discount")  #560 (line in Coconut source)


@pytest.mark.parametrize("limit", [  #563 (line in Coconut source)
    F.median(amount) * 10, F.over(["country",], F.median(amount)) * 10])  #564 (line in Coconut source)
def test_purchases(limit):  #566 (line in Coconut source)
    assert (  #567 (line in Coconut source)
        (D.sortBy)([D.Asc(F.text("country")),],  #572 (line in Coconut source)
        (D.aggregate)([(as_)(F.sum(amount - discount), "total"),],  #571 (line in Coconut source)
        (D.groupBy)(["country",],  #570 (line in Coconut source)
        (D.filter)((_coconut_op_U2e_U3c_U3d_U2e)(amount, limit), purchases))))  #569 (line in Coconut source)
        ) == D.fromColumns({"country": ["France", "UK", "US"], "total": [101.0, 105.0, 285.0]})  #573 (line in Coconut source)



def test_over():  #576 (line in Coconut source)
    means = D.derive("mean", F.over(["country",], F.mean(amount)), purchases)  #577 (line in Coconut source)
    assert _values("mean", D.take(1, means)) == (5300 / 3,)  #578 (line in Coconut source)
    counts = D.derive("n", F.over(["country",], F.count(amount)), purchases)  #579 (line in Coconut source)
    assert _values("n", counts) == (3,) * 9  #580 (line in Coconut source)
    values = D.fromColumns({"g": ["A", "A", "B", "B"], "v": [10.0, 20.0, 100.0, 200.0]})  #581 (line in Coconut source)
    assert _values(  #582 (line in Coconut source)
        "d", D.derive("d", F.double("v") - F.over(["g",], F.mean(F.double("v"))), values)  #583 (line in Coconut source)
        ) == (-5.0, 5.0, -50.0, 50.0)  #584 (line in Coconut source)


# Functions in expressions:



lists = D.fromColumns({  #590 (line in Coconut source)
    "xs": [[1, -2, 3], [], [-4, 5], [6,]],  #591 (line in Coconut source)
    "a": [10, 20, 30, 40],  #592 (line in Coconut source)
    "b": [2, 0, 5, 0],  #593 (line in Coconut source)
    "k": ["u", "v", "u", "v"]})  #594 (line in Coconut source)
inc = _coconut_partial(F.lift, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #596 (line in Coconut source)


@pytest.mark.parametrize("expr,expected", [  #599 (line in Coconut source)
    (F.listFilter(lambda x: (_coconut_op_U2e_U3e_U2e)(x, 0), F.col("xs")), [[1, 3], [], [5,], [6,]]),  #600 (line in Coconut source)
    (F.listMap(lambda x: x * x, F.col("xs")), [[1, 4, 9], [], [16, 25], [36,]]),  #601 (line in Coconut source)
    (F.listMap(lambda x: x + F.int("a"), F.col("xs")), [[11, 8, 13], [], [26, 35], [46,]]), (  #602 (line in Coconut source)
        F.ifThenElse((_coconut_op_U2e_U2f_U3d_U2e)(  #604 (line in Coconut source)
            F.int("b"), 0), F.lift2((_coconut.operator.floordiv), F.int("a"), F.int("b")), 0),  #605 (line in Coconut source)
        [5, 0, 6, 0]), (  #607 (line in Coconut source)
        F.listMap(  #610 (line in Coconut source)
            lambda x: F.ifThenElse((_coconut_op_U2e_U2f_U3d_U2e)(  #611 (line in Coconut source)
                F.int("b"), 0), x + F.div(F.int("a"), F.int("b")), 0),  #612 (line in Coconut source)
            F.col("xs")),  #614 (line in Coconut source)
        [[6, 3, 8], [], [2, 11], [0,]]),  #616 (line in Coconut source)
    (inc(F.over(["k",], F.sum(F.int("a")))), [41, 61, 41, 61])])  #618 (line in Coconut source)
def test_functions_in_expressions(expr, expected):  #620 (line in Coconut source)
    found = _values("out", D.derive("out", expr, lists))  #621 (line in Coconut source)
    assert [list(x) if (_coconut.isinstance)(x, (list, tuple)) else x for x in found] == expected  #622 (line in Coconut source)


# Records, and charts:



class Player(_coconut.NamedTuple("Player", [("name", 'str'), ("score", 'Maybe[int]')])):  #628 (line in Coconut source)
    __slots__ = ()  #628 (line in Coconut source)
    _coconut_is_data = True  #628 (line in Coconut source)
    __match_args__ = ('name', 'score')  #628 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #628 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #628 (line in Coconut source)
    def __eq__(self, other):  #628 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #628 (line in Coconut source)
    def __hash__(self):  #628 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #628 (line in Coconut source)
    if not TYPE_CHECKING:  #628 (line in Coconut source)
        name: str  #628 (line in Coconut source)
        score: Maybe[int]  #628 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #628 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #628 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #628 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #628 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #628 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, score,) = _coconut.data_field_getters(2)  #628 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #628 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'score'))  #628 (line in Coconut source)


def test_records():  #631 (line in Coconut source)
    players = [Player("ada", Just(3)), Player("bob", nothing)]  #632 (line in Coconut source)
    df = D.fromRecords(players)  #633 (line in Coconut source)
    assert df == D.fromColumns({"name": ["ada", "bob"], "score": [Just(3), nothing]})  #634 (line in Coconut source)
    assert D.toRecords(Player, df) == players  #635 (line in Coconut source)
    assert D.toRecords(Player, D.fromRecords([], Player)) == []  #636 (line in Coconut source)
    assert "score" in str(raised(lambda: D.toRecords(Player, D.exclude(["score",], df))))  #637 (line in Coconut source)



def test_rows():  #640 (line in Coconut source)
    df = D.fromColumns({"a": [1, 2], "b": ["x", "y"]})  #641 (line in Coconut source)
    assert D.toRowList(df) == [{"a": 1, "b": "x"}, {"a": 2, "b": "y"}]  #642 (line in Coconut source)
    row = D.toRowVector(["a",], df)[1]  #643 (line in Coconut source)
    assert row == {"a": 2}  #644 (line in Coconut source)
    assert D.rowValue(F.int("a"), row) == 2  #645 (line in Coconut source)
    assert D.rowValue(F.mult(F.int("a"), F.add(F.int("a"), F.lit(1))), row) == 6  #646 (line in Coconut source)



@pytest.mark.parametrize("chart,title", [  #649 (line in Coconut source)
    (D.barChart(D.mkBar("country"), purchases), "count by country"), (  #650 (line in Coconut source)
        D.barChart(D.mkBar("country")._replace(y=Just("amount")), purchases),  #652 (line in Coconut source)
        "sum(amount) by country"),  #653 (line in Coconut source)
    (D.histogramChart(D.mkHistogram("amount"), purchases), "histogram of amount"),  #655 (line in Coconut source)
    (D.scatterChart(D.mkScatter("amount", "discount"), purchases), "amount vs discount"), (  #656 (line in Coconut source)
        D.lineChart(D.mkLine("amount", ["discount", "amount"]), purchases),  #658 (line in Coconut source)
        "discount, amount over amount"),  #659 (line in Coconut source)
    (D.pieChart(D.mkPie("country"), purchases), "count of country"), (  #661 (line in Coconut source)
        D.boxChart(D.mkBox(["amount", "discount"]), purchases),  #663 (line in Coconut source)
        "box plot of amount, discount"),  #664 (line in Coconut source)
    (D.correlationMatrixChart(purchases), "correlation matrix")])  #666 (line in Coconut source)
def test_charts(chart, title):  #668 (line in Coconut source)
    assert title in chart, TYPE_CHECKING or _coconut_assert_msg('title in chart', 'title', title, 'chart', chart)  #669 (line in Coconut source)



def test_other():  #672 (line in Coconut source)
    assert D.groupWithOther(2, [("a", 1.0), ("b", 5.0), ("c", 3.0), ("d", 1.0)]) == [  #673 (line in Coconut source)
        ("b", 5.0), ("c", 3.0), ("Other (2 items)", 2.0)]  #674 (line in Coconut source)
    assert D.groupWithOtherForPie(1, [("a", 1.0), ("b", 3.0)]) == [  #676 (line in Coconut source)
        ("b", 3.0), ("Other (1 items, 25%)", 1.0)]  #677 (line in Coconut source)


# What's missing:



with_maybes = D.fromColumns({  #684 (line in Coconut source)
    "x": [1, 2, 3],  #685 (line in Coconut source)
    "y": [Just(10), nothing, Just(30)],  #686 (line in Coconut source)
    "d": [1.5, 2.5, 3.5],  #687 (line in Coconut source)
    "md": [Just(10.5), nothing, Just(30.5)]})  #688 (line in Coconut source)
to_divide = D.fromColumns({  #690 (line in Coconut source)
    "x": [2, 4, 6],  #691 (line in Coconut source)
    "y": [Just(4), nothing, Just(6)],  #692 (line in Coconut source)
    "d": [1.0, 2.0, 3.0],  #693 (line in Coconut source)
    "md": [Just(1.0), nothing, Just(3.0)]})  #694 (line in Coconut source)
x, y, d, md = F.int("x"), F.maybeInt("y"), F.double("d"), F.maybeDouble("md")  #696 (line in Coconut source)


def _justs(p: T.Any, q: T.Any) -> _coconut.typing.Sequence[T.Any]:  #699 (line in Coconut source)
    return [Just(p), nothing, Just(q)]  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_justs)  #699 (line in Coconut source)


@pytest.mark.parametrize("expr,expected", [  #702 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(x  #703 (line in Coconut source)
    , y), _justs(11, 33)),  #712 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(y, x), _justs(11, 33)),  #713 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(x, x), [2, 4, 6]),  #714 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(  #715 (line in Coconut source)
    y, y), _justs(20, 60)),  #706 (line in Coconut source)
    ((_coconut_op_U2e_U2d)(x, y), _justs(-9, -27)),  #707 (line in Coconut source)
    ((_coconut_op_U2e_U3d_U3d)(x, y), _justs(False, False)),  #708 (line in Coconut source)
    ((_coconut_op_U2e_U3d_U3d)(x, 1), [True, False, False]),  #709 (line in Coconut source)
    (F.nullLift((_coconut_minus), y), _justs(-10, -30)),  #710 (line in Coconut source)
    (F.nullLift((_coconut_minus), x), [-1, -2, -3]),  #711 (line in Coconut source)
    (F.nullLift2((_coconut.operator.add), x, y), _justs(11, 33)),  #712 (line in Coconut source)
    (F.nullLift2((_coconut.operator.add),  #713 (line in Coconut source)
    y,  #717 (line in Coconut source)
    x)  #718 (line in Coconut source)
    , _justs(11, 33)),  #717 (line in Coconut source)
    (F.nullLift2((_coconut.operator.add), x, x), [2, 4, 6]), ((_coconut_op_U2e_U2b)(  #714 (line in Coconut source)
    x, d), [2.5, 4.5, 6.5]),  #715 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(d, x), [2.5, 4.5, 6.5]),  #716 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(y, d), _justs(11.5, 33.5)),  #717 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(x, md), _justs(11.5, 33.5)),  #718 (line in Coconut source)
    ((_coconut_op_U2e_U2b)(y, md), _justs(20.5, 60.5)),  #719 (line in Coconut source)
    ((_coconut_op_U2e_U2d)(x, d), [-0.5, -0.5, -0.5]),  #720 (line in Coconut source)
    ((_coconut_op_U2e_U2a)(x, d), [1.5, 5.0, 10.5]),  #721 (line in Coconut source)
    ((_coconut_op_U2e_U2d)(y, d), _justs(8.5, 26.5)),  #722 (line in Coconut source)
    ((_coconut_op_U2e_U2d)(x, md), _justs(-9.5, -27.5)),  #723 (line in Coconut source)
    ((_coconut_op_U2e_U2d)(y, md), _justs(-0.5, -0.5)),  #724 (line in Coconut source)
    ((_coconut_op_U2e_U2a)(y, d), _justs(15.0, 105.0)),  #725 (line in Coconut source)
    ((_coconut_op_U2e_U2a)(y, md), _justs(105.0, 915.0))])  #726 (line in Coconut source)
def test_arithmetic_with_missing(expr, expected):  #728 (line in Coconut source)
    assert D.getColumn("result", D.derive("result", expr, with_maybes)) == Just(  #729 (line in Coconut source)
        D.fromList(expected))  #730 (line in Coconut source)



@pytest.mark.parametrize("expr,expected", [  #734 (line in Coconut source)
    ((_coconut_op_U2e_U2f)(x, d), [2.0, 2.0, 2.0]),  #735 (line in Coconut source)
    ((_coconut_op_U2e_U2f)(d, x), [0.5, 0.5, 0.5]),  #736 (line in Coconut source)
    ((_coconut_op_U2e_U2f)(y, d), _justs(4.0, 2.0)),  #737 (line in Coconut source)
    ((_coconut_op_U2e_U2f)(x, md), _justs(2.0, 2.0)),  #738 (line in Coconut source)
    ((_coconut_op_U2e_U2f)(y, md), _justs(4.0, 2.0))])  #739 (line in Coconut source)
def test_division_with_missing(expr, expected):  #741 (line in Coconut source)
    assert D.getColumn("result", D.derive("result", expr, to_divide)) == Just(  #742 (line in Coconut source)
        D.fromList(expected))  #743 (line in Coconut source)



def test_apply():  #747 (line in Coconut source)
    assert _values("y", D.apply((_coconut_minus), "y", with_maybes)) == (  #748 (line in Coconut source)
        Just(-10),  #749 (line in Coconut source)
        nothing,  #750 (line in Coconut source)
        Just(-30))  #751 (line in Coconut source)
    assert _values("x", D.apply((_coconut_minus), "x", with_maybes)) == (-1, -2, -3)  #753 (line in Coconut source)



one_group_missing = D.fromColumns({  #756 (line in Coconut source)
    "k": "abababab",  #757 (line in Coconut source)
    "v": [  #758 (line in Coconut source)
        Just(1.0),  #759 (line in Coconut source)
        nothing,  #760 (line in Coconut source)
        Just(2.0),  #761 (line in Coconut source)
        nothing,  #762 (line in Coconut source)
        Just(3.0),  #763 (line in Coconut source)
        nothing,  #764 (line in Coconut source)
        Just(4.0),  #765 (line in Coconut source)
        nothing]})  #766 (line in Coconut source)
both_missing_some = D.fromColumns({  #769 (line in Coconut source)
    "k": "abababab",  #770 (line in Coconut source)
    "v": [  #771 (line in Coconut source)
        Just(1.0),  #772 (line in Coconut source)
        Just(10.0),  #773 (line in Coconut source)
        Just(2.0),  #774 (line in Coconut source)
        nothing,  #775 (line in Coconut source)
        nothing,  #776 (line in Coconut source)
        Just(30.0),  #777 (line in Coconut source)
        Just(4.0),  #778 (line in Coconut source)
        nothing]})  #779 (line in Coconut source)
v = F.maybeDouble("v")  #782 (line in Coconut source)


@pytest.mark.parametrize("expr,df,expected", [  #785 (line in Coconut source)
    (F.sumMaybe(v), one_group_missing, [10.0, 0.0]),  #786 (line in Coconut source)
    (F.sumMaybe(v), both_missing_some, [7.0, 40.0]),  #787 (line in Coconut source)
    (F.meanMaybe(v), both_missing_some, [Just(7 / 3), Just(20.0)]),  #788 (line in Coconut source)
    (F.meanMaybe(v), one_group_missing, [Just(2.5), nothing]),  #789 (line in Coconut source)
    (F.meanMaybe((_coconut_op_U2e_U2b)(v, v)), both_missing_some, [Just(14 / 3), Just(40.0)]),  #790 (line in Coconut source)
    (F.medianMaybe(v), both_missing_some, [Just(2.0), Just(20.0)]),  #791 (line in Coconut source)
    (F.medianMaybe(v), one_group_missing, [Just(2.5), nothing]), (  #792 (line in Coconut source)
        F.stddevMaybe(v),  #794 (line in Coconut source)
        D.fromColumns({"k": "aaab", "v": [Just(1.0), nothing, Just(3.0), nothing]}),  #795 (line in Coconut source)
        [Just(2**0.5), nothing])])  #796 (line in Coconut source)
def test_aggregates_with_missing(expr, df, expected):  #799 (line in Coconut source)
    assert (  #800 (line in Coconut source)
        (D.sortBy)([D.Asc(F.text("k")),],  #804 (line in Coconut source)
        (D.aggregate)([(as_)(expr, "s"),],  #803 (line in Coconut source)
        (D.groupBy)(["k",], df)))  #802 (line in Coconut source)
        ) == D.fromColumns({"k": "ab", "s": expected})  #805 (line in Coconut source)



def test_statistics_with_missing():  #808 (line in Coconut source)
    assert D.meanMaybe(v, both_missing_some) == Just(9.4)  #809 (line in Coconut source)
    assert D.medianMaybe(v, both_missing_some) == Just(4.0)  #810 (line in Coconut source)
    none = D.fromColumns({"v": D.fromList([nothing, nothing], Maybe[float])})  #811 (line in Coconut source)
    assert (D.meanMaybe(v, none), D.medianMaybe(v, none)) == (nothing, nothing)  #812 (line in Coconut source)
    numbers2 = D.fromColumns({"n": [Just(1), nothing, Just(4)]})  #813 (line in Coconut source)
    assert D.meanMaybe(F.maybeInt("n"), numbers2) == Just(2.5)  #814 (line in Coconut source)
    assert raised(lambda: D.meanMaybe(F.maybeDouble("nope"), none)) is not None  #815 (line in Coconut source)


# Functions:



@pytest.mark.parametrize("expr,expected", [  #821 (line in Coconut source)
    (F.sum(F.int("A")), [55,] * 10),  #822 (line in Coconut source)
    (F.pow(F.int("A") + F.lit(1), 2), [4, 9, 16, 25, 36, 49, 64, 81, 100, 121])])  #823 (line in Coconut source)
def test_functions(expr, expected):  #825 (line in Coconut source)
    df = D.fromColumns({"A": range(1, 11)})  #826 (line in Coconut source)
    assert list(_values("out", D.derive("out", expr, df))) == expected  #827 (line in Coconut source)



def test_days_between():  #830 (line in Coconut source)
    dates = D.fromColumns({  #831 (line in Coconut source)
        "start": [fromGregorian(2024, 3, 1),], "end": [fromGregorian(2024, 3, 10),]})  #832 (line in Coconut source)
    start, end = F.col("start"), F.col("end")  #834 (line in Coconut source)
    assert _values("d", D.derive("d", F.daysBetween(start, end), dates)) == (-9,)  #835 (line in Coconut source)
    assert _values("d", D.derive("d", F.daysBetween(end, start), dates)) == (9,)  #836 (line in Coconut source)


# JSON:



@pytest.mark.parametrize("content,size", [  #842 (line in Coconut source)
    ('[{"name":"Alice","age":30},{"name":"Bob","age":25}]', (2, 2)),  #843 (line in Coconut source)
    ('[{"flag":true},{"flag":false}]', (2, 1)),  #844 (line in Coconut source)
    ('[{"x":1},{"x":"hello"}]', (2, 1)),  #845 (line in Coconut source)
    ("[{},{}]", (2, 0))])  #846 (line in Coconut source)
def test_json_sizes(content, size):  #848 (line in Coconut source)
    assert D.dimensions(fromRight(D.empty, D.readJSONEither(content))) == size  #849 (line in Coconut source)



@pytest.mark.parametrize("content", [  #852 (line in Coconut source)
    "[]", '{"name":"Alice"}', "[1, 2, 3]", "not valid json at all"])  #853 (line in Coconut source)
def test_invalid_json(content):  #855 (line in Coconut source)
    assert isLeft(D.readJSONEither(content))  #856 (line in Coconut source)



@_coconut_tco  #859 (line in Coconut source)
def _from_json(content: str) -> D.DataFrame:  #859 (line in Coconut source)
    return _coconut_tail_call_of(fromRight)(  #859 (line in Coconut source)
        D.empty, D.readJSONEither(content))  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_json)  #859 (line in Coconut source)


def test_json():  #864 (line in Coconut source)
    some = _from_json('[{"a":1,"b":2},{"a":3}]')  #865 (line in Coconut source)
    assert D.hasMissing(D.unsafeGetColumn("b", some, "test"))  #866 (line in Coconut source)
    sparse = _from_json('[{}, {"x":null}, {"x":2,"y":null}, {"x":3.5}]')  #867 (line in Coconut source)
    assert _values("x", sparse) == (nothing, nothing, Just(2.0), Just(3.5))  #868 (line in Coconut source)
    assert _values("y", sparse) == (nothing,) * 4  #869 (line in Coconut source)
    nested = _from_json(  #870 (line in Coconut source)
        '[{"a":{"b":[null,{"c":true}]},"a.b":0},{"a":{}},{},{"a":false}]')  #871 (line in Coconut source)
    assert D.nColumns(nested) == 2  #873 (line in Coconut source)
    assert [  #874 (line in Coconut source)
        encode(cell.x).decode() if (isinstance)(cell, Just) else None  #875 (line in Coconut source)
        for cell in _values("a", nested)  #876 (line in Coconut source)
        ] == ['{"b":[null,{"c":true}]}', "{}", None, "false"]  #877 (line in Coconut source)
    large = _from_json('[{"id":1},{"id":9007199254740993}]')  #878 (line in Coconut source)
    assert encode(_values("id", large)[-1]).decode() == "9007199254740993"  #879 (line in Coconut source)



def test_json_lines(tmp_path):  #882 (line in Coconut source)
    path = tmp_path / "rows.jsonl"  #883 (line in Coconut source)
    path.write_bytes(b'{"a":1}\r\n\n{"a":2,"b":true}')  #884 (line in Coconut source)
    assert D.dimensions(unIO(D.readJSON(str(path)))) == (2, 2)  #885 (line in Coconut source)
    path.write_bytes(b' [\n{"a":1}\n]')  #886 (line in Coconut source)
    assert D.nRows(unIO(D.readJSON(str(path)))) == 1  #887 (line in Coconut source)
    path.write_bytes(b'{"a":1}\n\n{')  #888 (line in Coconut source)
    assert "line 3" in str(raised(lambda: unIO(D.readJSON(str(path)))))  #889 (line in Coconut source)
    path.write_text(  #890 (line in Coconut source)
        '{"id":1,"metadata":{"library":"Pandas","problem_id":0,"active":true,'  #891 (line in Coconut source)
        + '"extra":null},"tags":["a","b"]}\n'  #892 (line in Coconut source)
        + '{"id":2,"metadata":{"library":"NumPy","nested":{"k":[1,false]}},"tags":[]}\n')  #893 (line in Coconut source)
    df = unIO(D.readJSON(str(path)))  #895 (line in Coconut source)
    assert D.toCsv(df) == (  #896 (line in Coconut source)
        "id,metadata,tags\n"  #897 (line in Coconut source)
        + '1.0,"{""library"":""Pandas"",""problem_id"":0,""active"":true,""extra"":null}",'  #898 (line in Coconut source)
        + '"[""a"",""b""]"\n'  #899 (line in Coconut source)
        + '2.0,"{""library"":""NumPy"",""nested"":{""k"":[1,false]}}",[]\n')  #900 (line in Coconut source)
    assert '["a","b"]' in str(df)  #902 (line in Coconut source)


# Writing CSV:



@pytest.mark.parametrize("columns,expected", [(  #908 (line in Coconut source)
        {"name": ["Alice", "Bob", "Charlie"], "age": [30, 25, 35]},  #910 (line in Coconut source)
        "name,age\nAlice,30\nBob,25\nCharlie,35\n"), (  #911 (line in Coconut source)
        {"name": [nothing, Just("Alice")], "age": [Just(30), nothing]},  #914 (line in Coconut source)
        "name,age\nnull,30\nAlice,null\n"),  #915 (line in Coconut source)
    ({}, ""),  #917 (line in Coconut source)
    ({"value": [1.5, 2.0, 2.5]}, "value\n1.5\n2.0\n2.5\n"), (  #918 (line in Coconut source)
        {"prompt": ["Problem:\nLine 2", "Single line"], "code": ["f x\n  = x", "id"]},  #920 (line in Coconut source)
        'prompt,code\n"Problem:\nLine 2","f x\n  = x"\nSingle line,id\n'), ({  #921 (line in Coconut source)
            "a,b": ["hello, world", 'say "hi"', "line1\r\nline2"],  #925 (line in Coconut source)
            'col"2': ["plain", 'a,"b"\nc', "ok"]},  #926 (line in Coconut source)
        '"a,b","col""2"\n"hello, world",plain\n"say ""hi""","a,""b""\nc"\n'  #928 (line in Coconut source)
        + '"line1\r\nline2",ok\n')])  #929 (line in Coconut source)
def test_to_csv(columns, expected):  #932 (line in Coconut source)
    assert D.toCsv(D.fromColumns(columns)) == expected  #933 (line in Coconut source)



def test_write_csv(tmp_path):  #936 (line in Coconut source)
    df = D.fromColumns({"x": ["a\tb", "a,b"], "y": ["line1\nline2", "plain"]})  #937 (line in Coconut source)
    assert D.toSeparated("\t", df) == 'x\ty\n"a\tb"\t"line1\nline2"\na,b\tplain\n'  #938 (line in Coconut source)
    path = str(tmp_path / "round.csv")  #939 (line in Coconut source)
    for_round = D.fromColumns({  #940 (line in Coconut source)
        "context": [Just("import qualified DataFrame as D\n"), nothing],  #941 (line in Coconut source)
        "prompt": [  #942 (line in Coconut source)
            Just('I have a "dataframe", with commas, and\nlines.'),  #943 (line in Coconut source)
            Just("Simple")],  #944 (line in Coconut source)
        "n": [1, 2]})  #946 (line in Coconut source)
    unIO(D.writeCsv(path, for_round))  #948 (line in Coconut source)
    assert unIO(D.readCsv(path)) == for_round  #949 (line in Coconut source)


# Types from texts:



@pytest.mark.parametrize("texts,expected", [  #955 (line in Coconut source)
    (["True", "FALSE"], [True, False]),  #956 (line in Coconut source)
    (["1", "-42"], [1, -42]),  #957 (line in Coconut source)
    (["1", "2.5"], [1.0, 2.5]),  #958 (line in Coconut source)
    (["1e3", "0.5"], [1000.0, 0.5]), (  #959 (line in Coconut source)
        ["2024-01-02", "1999-12-31"],  #961 (line in Coconut source)
        [fromGregorian(2024, 1, 2), fromGregorian(1999, 12, 31)]),  #962 (line in Coconut source)
    (["abc", "1"], ["abc", "1"]),  #964 (line in Coconut source)
    ([" 42 ",], [42,]),  #965 (line in Coconut source)
    ([*map(str, range(150)), "0.5"], [*map(float, range(150)), 0.5]),  #966 (line in Coconut source)
    ([*map(str, range(150)), "x"], [*map(str, range(150)), "x"]),  #967 (line in Coconut source)
    (["1", "", "2.5"], [Just(1.0), nothing, Just(2.5)])])  #968 (line in Coconut source)
def test_types_from_texts(texts, expected):  #970 (line in Coconut source)
    options = D.defaultParseOptions._replace(sampleSize=10, parseSafe=D.NoSafeRead())  #971 (line in Coconut source)
    assert D.parseDefault(options, D.fromList(texts)) == D.fromList(expected)  #972 (line in Coconut source)
    content = "".join([f"{x},1\n" for x in ["x,y", *texts][1:]])  #973 (line in Coconut source)
    df = D.decodeSeparated(D.defaultReadOptions, "x,y\n" + content)  #974 (line in Coconut source)
    assert D.getColumn("x", df) == Just(D.fromList(expected))  #975 (line in Coconut source)



def test_missing_indicators():  #978 (line in Coconut source)
    df = D.decodeSeparated(  #979 (line in Coconut source)
        D.defaultReadOptions, "x,y\nNA,1\nnan,2\nNothing,3\n ,4\nNULL,5\n")  #980 (line in Coconut source)
    assert (_values("x", df), _values("y", df)) == ((nothing,) * 5, (1, 2, 3, 4, 5))  #982 (line in Coconut source)
    other = D.defaultReadOptions._replace(missingIndicators=_coconut.frozenset(["foo"]))  #983 (line in Coconut source)
    found = D.decodeSeparated(other, "x\nfoo\nNA\n7\n")  #984 (line in Coconut source)
    assert _values("x", found) == (nothing, Just("NA"), Just("7"))  #985 (line in Coconut source)


# Columns put in, and changed:



def test_insert():  #991 (line in Coconut source)
    short = D.insert("new", ["a", "b", "c"], D.empty)  #992 (line in Coconut source)
    assert _values("new", short) == ("a", "b", "c")  #993 (line in Coconut source)
    assert D.insert("newer", ["a", "b", "c", "d", "e"], short) == D.fromColumns({  #994 (line in Coconut source)
        "new": [Just("a"), Just("b"), Just("c"), nothing, nothing],  #995 (line in Coconut source)
        "newer": ["a", "b", "c", "d", "e"]})  #996 (line in Coconut source)
    five = D.insert("new", [1, 2, 3, 4, 5], D.empty)  #998 (line in Coconut source)
    assert _values("newer", D.insert("newer", [1, 2], five)) == (  #999 (line in Coconut source)
        Just(1), Just(2), nothing, nothing, nothing)  #1000 (line in Coconut source)
    assert _values("newer", D.insertWithDefault(0, "newer", [1, 2], five)) == (  #1002 (line in Coconut source)
        1,  #1003 (line in Coconut source)
        2,  #1004 (line in Coconut source)
        0,  #1005 (line in Coconut source)
        0,  #1006 (line in Coconut source)
        0)  #1007 (line in Coconut source)
    assert D.dimensions(D.insert("new", [6, 7, 8, 9, 10], five)) == (5, 1)  #1009 (line in Coconut source)



def test_apply_to_some():  #1012 (line in Coconut source)
    df = D.fromColumns({"a": range(1, 7), "b": "uvwxyz"})  #1013 (line in Coconut source)
    assert _values("b", D.apply(const(1), "b", df)) == (1,) * 6  #1014 (line in Coconut source)
    assert _values("a", D.applyMany(const("x"), ["a", "b"], df)) == ("x",) * 6  #1015 (line in Coconut source)
    assert "test9" in str(raised(lambda: D.apply(ident, "test9", df)))  #1016 (line in Coconut source)
    if TYPE_CHECKING:  #1017 (line in Coconut source)
        _coconut_lambda_1 = (lambda n: (n % 2 == 0))  #1017 (line in Coconut source)
    else:  #1017 (line in Coconut source)
        def _coconut_lambda_1(n):  #1017 (line in Coconut source)
            return n % 2 == 0  #1017 (line in Coconut source)

    even = D.applyWhere((((lambda n: (n % 2 == 0)) if TYPE_CHECKING else _coconut_lambda_1)), "a", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), "a", df)  #1017 (line in Coconut source)
    assert _values("a", even) == (1, 3, 3, 5, 5, 7)  #1018 (line in Coconut source)
    assert "c" in str(raised(lambda: D.applyWhere(const(True), "c", ident, "a", df)))  #1019 (line in Coconut source)



def test_impute():  #1022 (line in Coconut source)
    df = D.fromColumns({"opt": [Just(1), nothing, Just(3)], "plain": [10, 20, 30]})  #1023 (line in Coconut source)
    assert _values("opt", D.impute(F.maybeInt("opt"), 0, df)) == (1, 0, 3)  #1024 (line in Coconut source)
    assert "missing" in str(raised(lambda: D.impute(F.maybeInt("missing"), 0, df)))  #1025 (line in Coconut source)
    assert "impute" in str(raised(lambda: D.impute(F.maybeInt("plain"), 0, df)))  #1026 (line in Coconut source)
    assert "column reference" in str(raised(lambda: D.impute(F.lit(Just(1)), 0, df)))  #1027 (line in Coconut source)


# Statistics (with the values of dataframe's tests):



@_coconut_tco  #1033 (line in Coconut source)
def _stat(f: T.Any, xs: _coconut.typing.Sequence[float]) -> T.Any:  #1033 (line in Coconut source)
    return _coconut_tail_call_of(f)(F.double("x"), D.fromColumns({"x": D.fromList(xs, float)}))  #1034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stat)  #1033 (line in Coconut source)


def test_statistics():  #1037 (line in Coconut source)
    odd = [179.94, 231.94, 839.06, 534.23, 248.94]  #1038 (line in Coconut source)
    assert _stat(D.median, odd) == 248.94  #1039 (line in Coconut source)
    assert _stat(D.median, [*odd, 276.37]) == pytest.approx(262.655)  #1040 (line in Coconut source)
    assert raised(lambda: _stat(D.median, [])) is not None  #1041 (line in Coconut source)
    assert _stat(D.skewness, [25.0, 27.0, 29.0, 31.0]) == pytest.approx(0.0)  #1042 (line in Coconut source)
    line = D.fromColumns({"a": [1.0, 2.0, 3.0], "b": [2.0, 4.0, 6.0]})  #1043 (line in Coconut source)
    assert D.correlation("a", "b", line) == Just(pytest.approx(1.0))  #1044 (line in Coconut source)
