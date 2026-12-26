#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dc564b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_esqueleto_json.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Esqueleto.PostgreSQL.JSON, with those of esqueleto."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Data.Aeson import Value  #10 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #10 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #11 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #11 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #11 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import insertMany_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #11 (line in Coconut source)
from prelude.Database.Esqueleto import not_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #11 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #11 (line in Coconut source)
from prelude.Database.Esqueleto import select  #11 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #11 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #24 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import JSONB  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import atPath  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import hasAllKeys  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import hasAnyKey  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import hasKey  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import jsonbVal  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import textAtPath  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import withoutPath  #25 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U2d_U3e_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U2d_U3e_U3e_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U40_U3e_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U3c_U40_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U7c_U7c_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U2d_U2e  #35 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import _coconut_op_U2d_U2d_U2e  #35 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple import SqlError  #44 (line in Coconut source)
from prelude.tests.databases import on_new_postgres  # NOQA (a fixture)  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)


class Json(_coconut.NamedTuple("Json", [("value", 'Value')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('value',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        value: Value  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #49 (line in Coconut source)


VALUES: T.List[T.Any] = [  #52 (line in Coconut source)
    None,  #53 (line in Coconut source)
    True,  #54 (line in Coconut source)
    1,  #55 (line in Coconut source)
    "test", [],  #56 (line in Coconut source)
    [1, True, None],  #58 (line in Coconut source)
    ["test", {"a": 3.14}, None, True],  #59 (line in Coconut source)
    {"a": 1, "b": False},  #60 (line in Coconut source)
    {"a": {"b": {"c": "message"}}}]  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@pytest.fixture  #65 (line in Coconut source)
def run(on_new_postgres: T.Any) -> T.Any:  #66 (line in Coconut source)
    ready = (  #67 (line in Coconut source)
        (seqM)(  #69 (line in Coconut source)
        runMigrationSilent(migrateModels([Json, Account])),  #68 (line in Coconut source)
        insertMany_([Json(toJSON(x)) for x in VALUES])))  #69 (line in Coconut source)
    return lambda action: on_new_postgres((seqM)(ready, action))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #65 (line in Coconut source)


def where(run: T.Any, *conds: T.Any) -> T.List[int]:  #74 (line in Coconut source)
    """The numbers of the values that all of the conditions are true of."""  #75 (line in Coconut source)

    @do  #77 (line in Coconut source)
    async def query() -> SqlQuery[T.Any]:  #78 (line in Coconut source)
        row = await from_(Json)  #79 (line in Coconut source)
        await where_(*[cond(row.value) for cond in conds])  #80 (line in Coconut source)
        await orderBy([asc(row.Id),])  #81 (line in Coconut source)
        return pure(row.Id)  #82 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(query, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #77 (line in Coconut source)


    return [key.unKey - 1 for key in run(select(query()))]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(where)  #74 (line in Coconut source)


@pytest.mark.parametrize("cond, expected", [  #87 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U2e)(v, "b")), jsonbVal(False)), [7,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U2e)(v, 1)),  #88 (line in Coconut source)
    jsonbVal(True)), [5,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U2e)((_coconut_op_U2d_U3e_U2e)((_coconut_op_U2d_U3e_U2e)(v,  #89 (line in Coconut source)
    "a"), "b"), "c")), jsonbVal("message")), [8,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U3e_U2e)(v,  #90 (line in Coconut source)
    "b")), "false"), [7,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U3e_U2e)(v, 1)),  #91 (line in Coconut source)
    "true"), [5,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U3e_U2e)((_coconut_op_U2d_U3e_U2e)((_coconut_op_U2d_U3e_U2e)(v,  #92 (line in Coconut source)
    "a"), "b"), "c")), "message"), [8,]),  #93 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((atPath)(v, ["a", "b", "c"])), jsonbVal("message")), [8,]),  #94 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((atPath)(v, ["1", "a"])), jsonbVal(3.14)), [6,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(  #95 (line in Coconut source)
    ((atPath)((atPath)(v, ["1",]), ["a",])), jsonbVal(3.14)), [6,]),  #96 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((textAtPath)(v, ["a", "b", "c"])), "message"), [8,]),  #97 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((textAtPath)(v, ["1", "a"])), "3.14"), [6,]), (lambda v: (_coconut_op_U3d_U3d_U2e)(  #98 (line in Coconut source)
    ((textAtPath)((atPath)(v, ["1",]), ["a",])), "3.14"), [6,]), (lambda v: (_coconut_op_U40_U3e_U2e)(v, 1), [2, 5]), (lambda v: (_coconut_op_U40_U3e_U2e)(v,  #99 (line in Coconut source)
    [{"a": 3.14},]), [6,]), (lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U3e_U2e)(v, 1),  #101 (line in Coconut source)
    {"a": 3.14}), [6,]), (lambda v: (_coconut_op_U3c_U40_U2e)(v, [1,])  #102 (line in Coconut source)
    , [2, 4]),  #103 (line in Coconut source)
    (lambda v: (_coconut_op_U3c_U40_U2e)(v, {"a": 1, "b": False, "c": None}), [7,]),  #104 (line in Coconut source)
    (lambda v: (_coconut_op_U3c_U40_U2e)(((atPath)(v, ["a", "b"])), {"b": False, "c": "message"}), [8,]),  #105 (line in Coconut source)
    (lambda v: (hasKey)(v, "a"), [7, 8]),  #106 (line in Coconut source)
    (lambda v: (hasKey)(v, "test"), [3, 6]),  #107 (line in Coconut source)
    (lambda v: (hasKey)(((_coconut_op_U2d_U3e_U2e)(v, "a")), "b"), [8,]),  #108 (line in Coconut source)
    (lambda v: (hasAnyKey)(v, ["b", "test"]), [3, 6, 7]),  #109 (line in Coconut source)
    (lambda v: (hasAnyKey)(v, ["a",]), [7, 8]), (lambda v:  #110 (line in Coconut source)
    (hasAnyKey)(((_coconut_op_U2d_U3e_U2e)(v, -3)), ["a",]), [6,]),  #111 (line in Coconut source)
    (lambda v: (hasAnyKey)(v, []), []),  #112 (line in Coconut source)
    (lambda v: (hasAllKeys)(v, ["test",]), [3, 6]),  #113 (line in Coconut source)
    (lambda v: (hasAllKeys)(v, ["a", "b"]), [7,]), (lambda v:  #114 (line in Coconut source)
    (hasAllKeys)(((_coconut_op_U2d_U3e_U2e)(v, "a")), ["b",]), [8,]),  #115 (line in Coconut source)
    (lambda v: (hasAllKeys)(v, []), list(range(9))),  #116 (line in Coconut source)
    (lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U3e_U2e)(((_coconut_op_U7c_U7c_U2e)(v, ["a", "b"])), 4)), "b"), [5,]), (lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U3e_U2e)(((_coconut_op_U7c_U7c_U2e)(v, [False,])), 0), 1), [2, 5])])  #117 (line in Coconut source)
def test_operators(run: T.Any, cond: T.Any, expected: T.List[int]) -> None:  #120 (line in Coconut source)
    assert where(run, cond) == expected  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operators)  #87 (line in Coconut source)


is_object = lambda v: (_coconut_op_U40_U3e_U2e)(v, {})  #124 (line in Coconut source)
is_array = lambda v: (_coconut_op_U40_U3e_U2e)(v, [])  #125 (line in Coconut source)


@pytest.mark.parametrize("conds, expected", [  #128 (line in Coconut source)
    ((is_object, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U7c_U7c_U2e)(v, {"x": True}), {"x": True})), [7, 8]), (  #129 (line in Coconut source)
        (lambda v: not_(is_object(v)), lambda v: (_coconut_op_U3d_U3d_U2e)(((_coconut_op_U2d_U3e_U3e_U2e)((_coconut_op_U7c_U7c_U2e)(jsonbVal("test1"), v), 0)), "test1")),  #131 (line in Coconut source)
        list(range(7))),  #132 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U2e)(v, 0), [True,])), [5, 6]),  #134 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U2e)(v, -1), [None,])), [6,]),  #135 (line in Coconut source)
    ((is_object, lambda v: (hasAllKeys)(((_coconut_op_U2d_U2e)(v, "b")), ["a", "b"])), []),  #136 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U2e)(v, "test"), ["test",])), []),  #137 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U2d_U2e)(v, ["test", "a"]), ["test",])), []),  #138 (line in Coconut source)
    ((is_object, lambda v: (_coconut_op_U3c_U40_U2e)((_coconut_op_U2d_U2d_U2e)(v, ["a", "b"]), {})), [7, 8]),  #139 (line in Coconut source)
    ((is_object, lambda v: (_coconut_op_U3c_U40_U2e)((_coconut_op_U2d_U2d_U2e)(v, ["b",]), {"a": 1})), [7,]),  #140 (line in Coconut source)
    ((is_object, lambda v: (_coconut_op_U40_U3e_U2e)((_coconut_op_U2d_U2d_U2e)(v, []), {"b": False})), [7,]),  #141 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((withoutPath)(v, ["1", "a"]), [{},])), [6,]),  #142 (line in Coconut source)
    ((is_array, lambda v: (_coconut_op_U40_U3e_U2e)((withoutPath)(v, ["-3", "a"]), [{},])), [6,]), ((  #143 (line in Coconut source)
            is_object,  #146 (line in Coconut source)
            lambda v: (_coconut_op_U40_U3e_U2e)((withoutPath)(v, ["a", "b", "c"]), {"a": {"b": {"c": "message"}}})), []),  #147 (line in Coconut source)
    ((is_object, lambda v: (hasKey)(((withoutPath)(v, ["a", "b"])), "b")), [7,])])  #151 (line in Coconut source)
def test_changing_operators(run: T.Any, conds: T.Any, expected: T.List[int]) -> None:  #153 (line in Coconut source)
    assert where(run, *conds) == expected  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_operators)  #128 (line in Coconut source)


@pytest.mark.parametrize("change", [  #157 (line in Coconut source)
    lambda v: (_coconut_op_U2d_U2e)(v, 0),  #158 (line in Coconut source)
    lambda v: (_coconut_op_U2d_U2d_U2e)(v, ["a",]),  #159 (line in Coconut source)
    lambda v: (withoutPath)(v, ["0",])])  #160 (line in Coconut source)
def test_errors(run: T.Any, change: T.Any) -> None:  #162 (line in Coconut source)
    error = raised(lambda: where(run, lambda v: (_coconut_op_U40_U3e_U2e)(change(v), [])))  #163 (line in Coconut source)
    assert (isinstance)(error, SqlError) and error.sqlState == "22023"  #164 (line in Coconut source)


# Fields of any type:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #157 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("theme", 'str'), ("sizes", '_coconut.typing.Sequence[int]')])):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('theme', 'sizes')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        theme: str  #170 (line in Coconut source)
        sizes: _coconut.typing.Sequence[int]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (theme, sizes,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('theme', 'sizes'))  #170 (line in Coconut source)


class Account(_coconut.NamedTuple("Account", [("name", 'str'), ("settings", 'JSONB[Settings]')])):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('name', 'settings')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        name: str  #173 (line in Coconut source)
        settings: JSONB[Settings]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, settings,) = _coconut.data_field_getters(2)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'settings'))  #173 (line in Coconut source)


def test_JSONB(run: T.Any) -> None:  #176 (line in Coconut source)
    settings = [JSONB(Settings("dark", [1, 2])), JSONB(Settings("light", []))]  #177 (line in Coconut source)

    @do  #179 (line in Coconut source)
    async def results() -> SqlPersistT[T.Any]:  #180 (line in Coconut source)
        await insertMany_([Account("Ann", settings[0]), Account("Bob", settings[1])])  #181 (line in Coconut source)
        everyone = await select(from_(Account).__fmap__(((lambda _coconut_obj: _coconut_obj.settings) if TYPE_CHECKING else _coconut.operator.attrgetter("settings"))))  #182 (line in Coconut source)
        dark = await select(dark_sizes())  #183 (line in Coconut source)
        return pure((everyone, dark))  #184 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(results, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #179 (line in Coconut source)


    @do  #186 (line in Coconut source)
    async def dark_sizes() -> SqlQuery[T.Any]:  #187 (line in Coconut source)
        a = await from_(Account)  #188 (line in Coconut source)
        await where_((_coconut_op_U40_U3e_U2e)(a.settings, {"theme": "dark"}))  #189 (line in Coconut source)
        return pure((a.name, (_coconut_op_U2d_U3e_U2e)(a.settings, "sizes"), (_coconut_op_U2d_U3e_U3e_U2e)((_coconut_op_U2d_U3e_U2e)(a.settings, "sizes"), 0)))  #190 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dark_sizes, None, lambda: {"SqlQuery": lambda: SqlQuery, "T": lambda: T})  #186 (line in Coconut source)


    everyone, dark = run(results())  #192 (line in Coconut source)
    assert everyone == settings, TYPE_CHECKING or _coconut_assert_msg('everyone == settings', 'everyone', everyone, 'settings', settings)  #193 (line in Coconut source)
    assert dark == [("Ann", Just(toJSON([1, 2])), Just("1")),]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_JSONB)  #176 (line in Coconut source)


def test_JSONB_itself() -> None:  #197 (line in Coconut source)
    assert JSONB(3).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == JSONB(4)  #198 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #199 (line in Coconut source)
    assert JSONB.__parseJSON__(toJSON([1,]), _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]) == Right(JSONB([1,]))  #199 (line in Coconut source)
    assert JSONB.__fromPersistValue__(JSONB({"a": 1}).__toPersistValue__()) == Right(  #200 (line in Coconut source)
        JSONB({"a": 1}))  #201 (line in Coconut source)
    assert (isinstance)(JSONB.__parseJSON__(toJSON("x"), int), Left)  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_JSONB_itself)  #197 (line in Coconut source)
