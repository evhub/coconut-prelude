#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xebbbabee

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/Function.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.Function: functions of your own to call from SQL:

    def shout(text: str) -> str = text.upper() + "!"

    createFunction(conn, "shout", shout) `seqM` query_(str, conn, "SELECT shout(name) FROM users")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
import inspect as _inspect  #10 (line in Coconut source)
import types as _types  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Exception import try_  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Field  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import FieldParser  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import fromField  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import Connection  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.Internal import SQLError  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import ManyErrors  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #20 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _sql_data  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromSQLData  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    Function = _coconut.TypeAliasType("Function", '_coconut.typing.Callable[..., T.Any]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Function = _coconut_type_alias('Function', '_coconut.typing.Callable[..., T.Any]', _coconut.globals())  #25 (line in Coconut source)



@_coconut_tco  #28 (line in Coconut source)
def createFunction(  #28 (line in Coconut source)
    conn: Connection,  #29 (line in Coconut source)
    name: str,  #30 (line in Coconut source)
    func: Function,  #31 (line in Coconut source)
    deterministic: bool=False  #32 (line in Coconut source)
    ) -> IO[Either[T.Any, Unit]]:  #33 (line in Coconut source)
    """
    createFunction :: Function f => Connection -> Text -> f -> IO (Either Error ())
    -- converts the arguments to what func's parameters are annotated as; its
    --  result can be in IO, and is NULL if there's an exception. If it's
    --  always the same for the same arguments, say that it's deterministic,
    --  which lets SQLite call func less often
    """  #40 (line in Coconut source)
    _coconut_where_parsers_0, _coconut_where_rest_0 = _parameters(func)  #46 (line in Coconut source)
    _coconut_where_arity_0 = -1 if _coconut_where_rest_0 is not None else len(_coconut_where_parsers_0)  #47 (line in Coconut source)
    _coconut_where_remember_0 = modifyIORef(conn.connectionFunctions, lambda known: (  #48 (line in Coconut source)
        known | frozendict({name: known.get(name, frozenset()) | {_coconut_where_arity_0}})))  #49 (line in Coconut source)

    def _coconut_where_register_0() -> Unit:  #52 (line in Coconut source)
        conn.connectionHandle.create_function(  #53 (line in Coconut source)
            name,  #54 (line in Coconut source)
            _coconut_where_arity_0, _coconut_partial(_evaluated, func, _coconut_where_parsers_0, _coconut_where_rest_0),  #56 (line in Coconut source)
            deterministic=deterministic)  #57 (line in Coconut source)
        return ()  #59 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_register_0, None, lambda: {"Unit": lambda: Unit})  #52 (line in Coconut source)


    return _coconut_tail_call_of((bind))(try_(IO(lambda: _coconut_where_register_0()), SQLError),  #41 (line in Coconut source)
        (lambda result: (seqM)(_coconut_where_remember_0, IO.__pure__(  #42 (line in Coconut source)
            Right(())))  #43 (line in Coconut source)
        if (isinstance)(result, Right) else IO.__pure__(Left(result.x))))  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFunction)  #28 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def deleteFunction(conn: Connection, name: str) -> IO[Either[T.Any, Unit]]:  #62 (line in Coconut source)
    """
    deleteFunction :: Connection -> Text -> IO (Either Error ())
    -- whichever numbers of arguments it was created with; calling it is an
    --  SQLError from then on
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (fmap)(const(()), result), (bind)(readIORef(conn.connectionFunctions), (lambda known: try_(IO(lambda: consume((conn.connectionHandle.create_function(name, arity, None) for arity in known.get(name, ())))), SQLError))))  # type: ignore  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFunction)  #62 (line in Coconut source)


def _parameters(func: Function) -> (_coconut.typing.Tuple[T.List[FieldParser[T.Any]], _coconut.typing.Optional[FieldParser[T.Any]]]):  #76 (line in Coconut source)
    """How to convert func's arguments, and any others that it takes as well."""  #77 (line in Coconut source)
    params = (tuple)(_inspect.signature(func).parameters.values())  #78 (line in Coconut source)
    hints = T.get_type_hints(func) if (isinstance)(func, _types.FunctionType) else {}  #79 (line in Coconut source)

    @_coconut_tco  #81 (line in Coconut source)
    def parser(param: _inspect.Parameter) -> FieldParser[T.Any]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(fromField)(  #81 (line in Coconut source)
            hints.get(param.name, T.Any))  #82 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parser, None, lambda: {"_inspect": lambda: _inspect, "FieldParser": lambda: FieldParser, "T": lambda: T})  #81 (line in Coconut source)


    several = [parser(param) for param in params if param.kind == param.VAR_POSITIONAL]  #85 (line in Coconut source)
    one_each = [  #86 (line in Coconut source)
        parser(param) for param in params  #87 (line in Coconut source)
        if param.kind in (  #88 (line in Coconut source)
            param.POSITIONAL_ONLY, param.POSITIONAL_OR_KEYWORD  #89 (line in Coconut source)
        ) and param.default is param.empty]  #90 (line in Coconut source)
    return one_each, several[0] if several else None  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parameters)  #76 (line in Coconut source)


def _evaluated(  #95 (line in Coconut source)
    func: Function,  #96 (line in Coconut source)
    parsers: T.List[FieldParser[T.Any]],  #97 (line in Coconut source)
    rest: _coconut.typing.Optional[FieldParser[T.Any]],  #98 (line in Coconut source)
    *args: T.Any  #99 (line in Coconut source)
    ) -> T.Any:  #100 (line in Coconut source)
    """What SQLite gets from calling func."""  #101 (line in Coconut source)
    try:  #102 (line in Coconut source)
        result = func(*[  #103 (line in Coconut source)
            _converted(parser, x, i)  #104 (line in Coconut source)
            for i, (parser, x) in enumerate(zip([*parsers, *[rest,] * len(args)], args))])  #105 (line in Coconut source)
        return fromSQLData(toField(unIO(result) if (isinstance)(result, IO) else result))  #107 (line in Coconut source)
    except Exception:  #108 (line in Coconut source)
        return None  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #95 (line in Coconut source)


def _converted(parser: T.Any, x: T.Any, i: int) -> T.Any:  #112 (line in Coconut source)
    _coconut_case_match_to_0 = parser(Field(_sql_data(x), i))  #113 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #114 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #114 (line in Coconut source)
        y = _coconut.unmatched  #114 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Ok if TYPE_CHECKING or _coconut_type(Ok) is _coconut_type else _coconut_checkable(Ok)):  #114 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #114 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[0]  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
    if _coconut_case_match_check_0:  #114 (line in Coconut source)
        y = _coconut_match_set_name_y  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
        return y  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #116 (line in Coconut source)
            errors = _coconut.unmatched  #116 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors)):  #116 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #116 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_1[0]  #116 (line in Coconut source)
                _coconut_case_match_check_0 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_0:  #116 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            raise ManyErrors(errors)  #117 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Ok, 1)[0] or Ok) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #113 (line in Coconut source)
                _coconut.match_already_handled()  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #113 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #112 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "Function",  #121 (line in Coconut source)
    "createFunction",  #122 (line in Coconut source)
    "deleteFunction"]  #123 (line in Coconut source)
