#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb41d98f1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_persist_json.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Persist.Postgresql.JSON, with the cases of persistent-postgresql's JSONTest."""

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


from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.Control.Monad import mapM  #7 (line in Coconut source)
from prelude.Data.Aeson import Value  #8 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #8 (line in Coconut source)
from prelude.Database.Persist.Postgresql import BackendSpecificFilter  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import Key  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import SqlPersistT  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import entityFields  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import insertMany  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import migrateModels  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import runMigrationQuiet  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import selectList  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import showSqlType  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql import sqlType  #9 (line in Coconut source)
from prelude.Database.Persist.Postgresql.JSON import hasAllKeys  #21 (line in Coconut source)
from prelude.Database.Persist.Postgresql.JSON import hasAnyKey  #21 (line in Coconut source)
from prelude.Database.Persist.Postgresql.JSON import hasKey  #21 (line in Coconut source)
from prelude.Database.Persist.Postgresql.JSON import _coconut_op_U40_U3e_U2e  #26 (line in Coconut source)
from prelude.Database.Persist.Postgresql.JSON import _coconut_op_U3c_U40_U2e  #26 (line in Coconut source)
from prelude.tests.databases import on_new_postgres  # NOQA (a fixture)  #27 (line in Coconut source)


class Document(_coconut.NamedTuple("Document", [("json", 'Value')])):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('json',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        json: Value  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (json,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('json',))  #30 (line in Coconut source)


V = entityFields(Document)  #33 (line in Coconut source)

filled: T.List[T.Any] = [None, 4, "b", {}, [], {"test": [None,], "test2": "yes"}]  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
VALUES: T.Mapping[str, T.Any] = {  #36 (line in Coconut source)
    "null": None,  #37 (line in Coconut source)
    "boolT": True,  #38 (line in Coconut source)
    "boolF": False,  #39 (line in Coconut source)
    "num0": 0,  #40 (line in Coconut source)
    "num1": 1,  #41 (line in Coconut source)
    "numBig": 1234567890,  #42 (line in Coconut source)
    "numFloat": 0.0,  #43 (line in Coconut source)
    "numSmall": 0.0000000000000000123,  #44 (line in Coconut source)
    "numFloat2": 1.5,  #45 (line in Coconut source)
    "numBigFloat": 9876543210.123457,  #46 (line in Coconut source)
    "strNull": "",  #47 (line in Coconut source)
    "strObj": "{}",  #48 (line in Coconut source)
    "strArr": "[]",  #49 (line in Coconut source)
    "strA": "a",  #50 (line in Coconut source)
    "strTest": "testing",  #51 (line in Coconut source)
    "str2": "2",  #52 (line in Coconut source)
    "strFloat": "0.45876",  #53 (line in Coconut source)
    "arrNull": [],  #54 (line in Coconut source)
    "arrList": [[], [], [[], []]],  #55 (line in Coconut source)
    "arrList2": [[], [3, False], [[], [{},]]],  #56 (line in Coconut source)
    "arrFilled": filled,  #57 (line in Coconut source)
    "arrList3": [["a",], 1],  #58 (line in Coconut source)
    "arrList4": ["a", "b", "c", "d"],  #59 (line in Coconut source)
    "objNull": {},  #60 (line in Coconut source)
    "objTest": {"test": None, "test1": "no"},  #61 (line in Coconut source)
    "objDeep": {"c": 24.986, "foo": {"deep1": True}},  #62 (line in Coconut source)
    "objEmpty": {"": 9001},  #63 (line in Coconut source)
    "objFull": {"a": 1, "b": 2, "c": 3, "d": 4}}  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

CASES: T.List[(_coconut.typing.Tuple[T.Any, T.List[str]])] = [((_coconut_op_U40_U3e_U2e)(V.json, {})  #67 (line in Coconut source)
    # what an object has:
    , ["objNull", "objTest", "objDeep", "objEmpty", "objFull"]),  #69 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, {"test": None}), ["objTest",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #70 (line in Coconut source)
    {"foo": {}}), ["objDeep",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #71 (line in Coconut source)
    {"foo": "nope"}), []),  #72 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, {"foo": {"deep1": True}}), ["objDeep",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #73 (line in Coconut source)
    {"deep1": True}), []),  #74 (line in Coconut source)
    # what an array has:
    ((_coconut_op_U40_U3e_U2e)(V.json, []),  #76 (line in Coconut source)
        ["arrNull", "arrList", "arrList2", "arrFilled", "arrList3", "arrList4"]), ((_coconut_op_U40_U3e_U2e)(V.json, [4,])  #78 (line in Coconut source)
    , ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #80 (line in Coconut source)
    [None, "b"]), ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #81 (line in Coconut source)
    [[], "d"]), []),  #82 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, filled[::-1]), ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #83 (line in Coconut source)
    [*filled, False]), []),  #84 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, [{},]), ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #85 (line in Coconut source)
    [{"test": []},]), ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #86 (line in Coconut source)
    [{"test1": [None,]},]), []), ((_coconut_op_U40_U3e_U2e)(V.json, [[],])  #87 (line in Coconut source)
    , ["arrList", "arrList2", "arrFilled", "arrList3"]),  #88 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, [[3,],]), ["arrList2",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #89 (line in Coconut source)
    [[True, 3],]), []), ((_coconut_op_U40_U3e_U2e)(V.json,  #90 (line in Coconut source)
    4), ["arrFilled",]), ((_coconut_op_U40_U3e_U2e)(V.json, 99), []), ((_coconut_op_U40_U3e_U2e)(V.json,  #91 (line in Coconut source)
    "b"), ["arrFilled", "arrList4"]),  #93 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, "{}"), ["strObj",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #94 (line in Coconut source)
    {"test": [None,], "test2": "yes"}), []),  #95 (line in Coconut source)
    # and any other value:
    ((_coconut_op_U40_U3e_U2e)(V.json, "testing"), ["strTest",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #97 (line in Coconut source)
    "Testing"), []),  #98 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, "test"), []),  #99 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, {"testing": 1}), []),  #100 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, 1), ["num1", "arrList3"]),  #101 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, 0.0), ["num0", "numFloat"]),  #102 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, 123456789), []), ((_coconut_op_U40_U3e_U2e)(V.json,  #103 (line in Coconut source)
    "1"), []),  #104 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]), []),  #105 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, True), ["boolT",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #106 (line in Coconut source)
    False), ["boolF",]), ((_coconut_op_U40_U3e_U2e)(V.json,  #107 (line in Coconut source)
    "true"), []),  #108 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, toJSON(None)), ["null", "arrFilled"]),  #109 (line in Coconut source)
    ((_coconut_op_U40_U3e_U2e)(V.json, "null"), []),  #110 (line in Coconut source)
    # what has all of it:
    ((_coconut_op_U3c_U40_U2e)(V.json, {"test": None, "test1": "no", "blabla": []}), ["objNull", "objTest"]),  #112 (line in Coconut source)
    ((_coconut_op_U3c_U40_U2e)(V.json, [*filled, False]), ["null", "boolF", "arrNull", "arrFilled"]),  #113 (line in Coconut source)
    ((_coconut_op_U3c_U40_U2e)(V.json, "a"), ["strA",]), ((_coconut_op_U3c_U40_U2e)(V.json,  #114 (line in Coconut source)
    9876543210.123457), ["numBigFloat",]), ((_coconut_op_U3c_U40_U2e)(V.json, 9876543210.1234), []), ((_coconut_op_U3c_U40_U2e)(V.json,  #115 (line in Coconut source)
    None), ["null",]),  #117 (line in Coconut source)
    # its keys:
    ((hasKey)(V.json, "test"), ["objTest",]),  #119 (line in Coconut source)
    ((hasKey)(V.json, "deep1"), []),  #120 (line in Coconut source)
    ((hasKey)(V.json, "{}"), ["strObj",]),  #121 (line in Coconut source)
    ((hasKey)(V.json, ""), ["strNull", "objEmpty"]),  #122 (line in Coconut source)
    ((hasKey)(V.json, "b"), ["arrFilled", "arrList4", "objFull"]),  #123 (line in Coconut source)
    ((hasKey)(V.json, "a"), ["strA", "arrList4", "objFull"]),  #124 (line in Coconut source)
    ((hasKey)(V.json, "[]"), ["strArr",]),  #125 (line in Coconut source)
    ((hasKey)(V.json, "null"), []),  #126 (line in Coconut source)
    ((hasKey)(V.json, "true"), []), (  #127 (line in Coconut source)
        (hasAnyKey)(V.json, ["a", "b", "c"]),  #129 (line in Coconut source)
        ["strA", "arrFilled", "arrList4", "objDeep", "objFull"]),  #130 (line in Coconut source)
    ((hasAnyKey)(V.json, ["{}",]), ["strObj",]),  #132 (line in Coconut source)
    ((hasAnyKey)(V.json, ["test",]), ["objTest",]),  #133 (line in Coconut source)
    ((hasAnyKey)(V.json, ["deep1",]), []),  #134 (line in Coconut source)
    ((hasAnyKey)(V.json, []), []),  #135 (line in Coconut source)
    ((hasAnyKey)(V.json, ["true", "null", "1"]), []),  #136 (line in Coconut source)
    ((hasAnyKey)(V.json, ["[]",]), ["strArr",]),  #137 (line in Coconut source)
    ((hasAllKeys)(V.json, []), list(VALUES)),  #138 (line in Coconut source)
    ((hasAllKeys)(V.json, ["a",]), ["strA", "arrList4", "objFull"]),  #139 (line in Coconut source)
    ((hasAllKeys)(V.json, ["b", "c"]), ["arrList4", "objFull"]),  #140 (line in Coconut source)
    ((hasAllKeys)(V.json, ["{}",]), ["strObj",]),  #141 (line in Coconut source)
    ((hasAllKeys)(V.json, ["test",]), ["objTest",]),  #142 (line in Coconut source)
    ((hasAllKeys)(V.json, ["deep1",]), []),  #143 (line in Coconut source)
    ((hasAllKeys)(V.json, ["a", "e"]), []),  #144 (line in Coconut source)
    ((hasAllKeys)(V.json, ["[]",]), ["strArr",]),  #145 (line in Coconut source)
    ((hasAllKeys)(V.json, ["null",]), []),  #146 (line in Coconut source)
    ((hasAllKeys)(V.json, ["",]), ["strNull", "objEmpty"])]  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


def test_operators(on_new_postgres: T.Any) -> None:  #151 (line in Coconut source)
    @do  #152 (line in Coconut source)
    async def found() -> SqlPersistT[T.Any]:  #153 (line in Coconut source)
        await runMigrationQuiet(migrateModels([Document,]))  #154 (line in Coconut source)
        await insertMany([Document(toJSON(x)) for x in VALUES.values()])  #155 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(selectList(Document, [condition,], [])) for [condition, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
        else:  #156 (line in Coconut source)
            @_coconut_tco  #156 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_match_set_name_condition = _coconut_sentinel  #156 (line in Coconut source)
                    condition = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((condition, _))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #156 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((condition, _))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                _coconut_match_set_name_condition = _coconut_match_temp_0[0]  #156 (line in Coconut source)
                if _coconut_match_kwargs:  #156 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((condition, _))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #156 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((condition, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
                return _coconut_tail_call_of(selectList)(Document, [condition,], [])  #157 (line in Coconut source)

        return mapM(  #156 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(selectList(Document, [condition,], [])) for [condition, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), CASES)  #157 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #152 (line in Coconut source)


    names = {Key(Document, n): name for n, name in enumerate(VALUES, 1)}  #160 (line in Coconut source)
    results = [  #161 (line in Coconut source)
        sorted((names[row.entityKey] for row in rows)) for rows in on_new_postgres(found())]  #162 (line in Coconut source)
    assert results == [sorted(expected) for _, expected in CASES]  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operators)  #151 (line in Coconut source)


def test_values_come_back(on_new_postgres: T.Any) -> None:  #167 (line in Coconut source)
    @do  #168 (line in Coconut source)
    async def stored() -> SqlPersistT[T.Any]:  #169 (line in Coconut source)
        await runMigrationQuiet(migrateModels([Document,]))  #170 (line in Coconut source)
        await insertMany([Document(toJSON(x)) for x in VALUES.values()])  #171 (line in Coconut source)
        return selectList(Document, [], [])  #172 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stored, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #168 (line in Coconut source)


    assert [row.entityVal.json for row in on_new_postgres(stored())] == [  #174 (line in Coconut source)
        toJSON(x) for x in VALUES.values()]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values_come_back)  #167 (line in Coconut source)


def test_types() -> None:  #179 (line in Coconut source)
    assert showSqlType(sqlType(Value)) == "JSONB"  #180 (line in Coconut source)
    assert ((_coconut_op_U40_U3e_U2e)(V.json, 1)).filterFilter == BackendSpecificFilter("@>")  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #179 (line in Coconut source)
