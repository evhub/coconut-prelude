#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7ff2a52

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Database/PostgreSQL/Simple/TypeInfo/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.TypeInfo: what a type in the database is, which is
looked up once for each connection, unless every database has it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #10 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Oid  #11 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import _error_of  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import exec as _exec  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import fatalError  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Static import staticTypeInfo  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Array  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Attribute  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Basic  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Composite  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Range  #16 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import TypeInfo  #16 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def getTypeInfo(conn: Connection, oid: Oid) -> IO[TypeInfo]:  #21 (line in Coconut source)
    """
    getTypeInfo :: Connection -> Oid -> IO TypeInfo
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _type_info(conn, oid))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTypeInfo)  #21 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _type_info(conn: Connection, oid: Oid) -> TypeInfo:  #28 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := maybe(None, ident, staticTypeInfo(oid))) is None:  #29 (line in Coconut source)
        if (__coconut_none_coalesce_1__ := conn.connectionObjects.get(oid)) is None:  #30 (line in Coconut source)
            return _coconut_tail_call_of(_looked_up)(conn, oid)  #31 (line in Coconut source)
        return __coconut_none_coalesce_1__  #30 (line in Coconut source)
    return __coconut_none_coalesce_0__  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_info)  #28 (line in Coconut source)


def _rows(conn: Connection, sql: str) -> T.List[T.List[str]]:  #35 (line in Coconut source)
    result = unIO(_exec(conn, sql))  #36 (line in Coconut source)
    if result.status != PQ.TuplesOk():  #37 (line in Coconut source)
        raise _error_of(result.diagnostics, result.status)  #38 (line in Coconut source)
    return [[((b"" if value is None else value)).decode() for value in row] for row in result.rows]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #35 (line in Coconut source)


def _looked_up(conn: Connection, oid: Oid) -> TypeInfo:  #42 (line in Coconut source)
    found = _rows(  #43 (line in Coconut source)
        conn,  #44 (line in Coconut source)
        "SELECT typcategory, typdelim, typname, typelem, typrelid FROM pg_type"  #45 (line in Coconut source)
        + f" WHERE oid = {oid.unwrap()}")  #46 (line in Coconut source)
    if not found:  #48 (line in Coconut source)
        raise fatalError("invalid type oid")  #49 (line in Coconut source)
    info = _made(conn, oid, *found[0])  #50 (line in Coconut source)
    conn.connectionObjects[oid] = info  # NOQA (a cache)  #51 (line in Coconut source)
    return info  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #42 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _made(conn: Connection, oid: Oid, category: str, delim: str, name: str, elem: str, relid: str) -> TypeInfo:  #55 (line in Coconut source)

        if category == "A":  #65 (line in Coconut source)
            return Array(oid, "A", delim, name, _type_info(conn, Oid(int(elem))))  #66 (line in Coconut source)
        if category == "R":  #70 (line in Coconut source)
            return Range(oid, "R", delim, name, _type_info(conn, _number(_rows(  #75 (line in Coconut source)
                conn, f"SELECT rngsubtype FROM pg_range WHERE rngtypid = {oid.unwrap()}"))))  #76 (line in Coconut source)
        if category == "C":  #81 (line in Coconut source)
            return Composite(oid, "C", delim, name, Oid(int(relid)), [  #86 (line in Coconut source)
                Attribute(attribute, _type_info(conn, Oid(int(tp)))) for attribute, tp in _rows(  #87 (line in Coconut source)
                    conn,  #88 (line in Coconut source)
                    f"SELECT attname, atttypid FROM pg_attribute WHERE attrelid = {relid}"  #89 (line in Coconut source)
                    + " AND attnum > 0 AND NOT attisdropped ORDER BY attnum")])  #90 (line in Coconut source)
        return Basic(oid, category, delim, name)  #93 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 conn, oid, category, delim, name, elem, relid', {"conn": 'Connection', "oid": 'Oid', "category": 'str', "delim": 'str', "name": 'str', "elem": 'str', "relid": 'str', "return": 'TypeInfo'})  #55 (line in Coconut source)
    def _made(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (_coconut_match_args_len == 7) and ("conn" not in _coconut_match_kwargs) and ("oid" not in _coconut_match_kwargs) and ("delim" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ("elem" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                if _coconut_match_args[2] == "A":  #65 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_set_name_oid = _coconut_match_args[1]  #65 (line in Coconut source)
                    _coconut_match_set_name_delim = _coconut_match_args[3]  #65 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[4]  #65 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_args[5]  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #65 (line in Coconut source)
                oid = _coconut_match_set_name_oid  #65 (line in Coconut source)
                delim = _coconut_match_set_name_delim  #65 (line in Coconut source)
                name = _coconut_match_set_name_name  #65 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #65 (line in Coconut source)

                return _coconut_tail_call_of(Array)(oid, "A", delim, name, _type_info(conn, Oid(int(elem))))  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (_coconut_match_args_len == 7) and ("conn" not in _coconut_match_kwargs) and ("oid" not in _coconut_match_kwargs) and ("delim" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                if _coconut_match_args[2] == "R":  #67 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_set_name_oid = _coconut_match_args[1]  #67 (line in Coconut source)
                    _coconut_match_set_name_delim = _coconut_match_args[3]  #67 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[4]  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #67 (line in Coconut source)
                oid = _coconut_match_set_name_oid  #67 (line in Coconut source)
                delim = _coconut_match_set_name_delim  #67 (line in Coconut source)
                name = _coconut_match_set_name_name  #67 (line in Coconut source)

                return _coconut_tail_call_of(Range)(oid, "R", delim, name, _type_info(conn, _number(_rows(  #75 (line in Coconut source)
                    conn, f"SELECT rngsubtype FROM pg_range WHERE rngtypid = {oid.unwrap()}"))))  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (6 <= _coconut_match_args_len <= 7) and ("conn" not in _coconut_match_kwargs) and ("oid" not in _coconut_match_kwargs) and ("delim" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 6) != ("relid" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                if _coconut_match_args[2] == "C":  #78 (line in Coconut source)
                    _coconut_match_set_name_conn = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_oid = _coconut_match_args[1]  #78 (line in Coconut source)
                    _coconut_match_set_name_delim = _coconut_match_args[3]  #78 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[4]  #78 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("relid")  #78 (line in Coconut source)
                    _coconut_match_set_name_relid = _coconut_match_temp_0  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #78 (line in Coconut source)
                oid = _coconut_match_set_name_oid  #78 (line in Coconut source)
                delim = _coconut_match_set_name_delim  #78 (line in Coconut source)
                name = _coconut_match_set_name_name  #78 (line in Coconut source)
                relid = _coconut_match_set_name_relid  #78 (line in Coconut source)

                return _coconut_tail_call_of(Composite)(oid, "C", delim, name, Oid(int(relid)), [  #86 (line in Coconut source)
                    Attribute(attribute, _type_info(conn, Oid(int(tp)))) for attribute, tp in _rows(  #87 (line in Coconut source)
                        conn,  #88 (line in Coconut source)
                        f"SELECT attname, atttypid FROM pg_attribute WHERE attrelid = {relid}"  #89 (line in Coconut source)
                        + " AND attnum > 0 AND NOT attisdropped ORDER BY attnum")])  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (_coconut_match_args_len == 7) and ("oid" not in _coconut_match_kwargs) and ("category" not in _coconut_match_kwargs) and ("delim" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_oid = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_set_name_category = _coconut_match_args[2]  #93 (line in Coconut source)
                _coconut_match_set_name_delim = _coconut_match_args[3]  #93 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[4]  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                oid = _coconut_match_set_name_oid  #93 (line in Coconut source)
                category = _coconut_match_set_name_category  #93 (line in Coconut source)
                delim = _coconut_match_set_name_delim  #93 (line in Coconut source)
                name = _coconut_match_set_name_name  #93 (line in Coconut source)

                return _coconut_tail_call_of(Basic)(oid, category, delim, name)  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _made', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def _number(rows: T.List[T.List[str]]) -> Oid:  #96 (line in Coconut source)
    return _coconut_tail_call_of(Oid)(int(rows[0][0]))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #96 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "getTypeInfo", "TypeInfo", "Basic", "Array", "Range", "Composite", "Attribute"]  #100 (line in Coconut source)
