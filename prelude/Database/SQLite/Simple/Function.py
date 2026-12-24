#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdaa3580e

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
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
    conn: Connection, name: str, func: Function, deterministic: bool=False  #29 (line in Coconut source)
    ) -> IO[Either[T.Any, Unit]]:  #30 (line in Coconut source)
    """
    createFunction :: Function f => Connection -> Text -> f -> IO (Either Error ())
    -- converts the arguments to what func's parameters are annotated as; its
    --  result can be in IO, and is NULL if there's an exception. If it's
    --  always the same for the same arguments, say that it's deterministic,
    --  which lets SQLite call func less often
    """  #37 (line in Coconut source)
    _coconut_where_parsers_0, _coconut_where_rest_0 = _parameters(func)  #41 (line in Coconut source)
    _coconut_where_arity_0 = -1 if _coconut_where_rest_0 is not None else len(_coconut_where_parsers_0)  #42 (line in Coconut source)
    _coconut_where_remember_0 = modifyIORef(conn.connectionFunctions, lambda known: (  #43 (line in Coconut source)
        known | frozendict({name: known.get(name, frozenset()) | {_coconut_where_arity_0}})))  #44 (line in Coconut source)

    def _coconut_where_register_0() -> Unit:  #47 (line in Coconut source)
        conn.connectionHandle.create_function(  #48 (line in Coconut source)
            name, _coconut_where_arity_0, _coconut_partial(_evaluated, func, _coconut_where_parsers_0, _coconut_where_rest_0), deterministic=deterministic)  #49 (line in Coconut source)
        return ()  #51 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_register_0, None, lambda: {"Unit": lambda: Unit})  #47 (line in Coconut source)


    return _coconut_tail_call_of((bind))(try_(IO(lambda: _coconut_where_register_0()), SQLError),  #38 (line in Coconut source)
        (lambda result: (seqM)(_coconut_where_remember_0, IO.__pure__(Right(()))) if (isinstance)(result, Right) else IO.__pure__(Left(result.x))))  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFunction)  #28 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def deleteFunction(conn: Connection, name: str) -> IO[Either[T.Any, Unit]]:  #54 (line in Coconut source)
    """
    deleteFunction :: Connection -> Text -> IO (Either Error ())
    -- whichever numbers of arguments it was created with; calling it is an
    --  SQLError from then on
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda result: (fmap)(const(()), result), (bind)(readIORef(conn.connectionFunctions), (lambda known: try_(IO(lambda: consume((conn.connectionHandle.create_function(name, arity, None) for arity in known.get(name, ())))), SQLError))))  # type: ignore  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFunction)  #54 (line in Coconut source)


def _parameters(func: Function) -> (_coconut.typing.Tuple[T.List[FieldParser[T.Any]], _coconut.typing.Optional[FieldParser[T.Any]]]):  #68 (line in Coconut source)
    """How to convert func's arguments, and any others that it takes as well."""  #69 (line in Coconut source)
    params = (tuple)(_inspect.signature(func).parameters.values())  #70 (line in Coconut source)
    hints = T.get_type_hints(func) if (isinstance)(func, _types.FunctionType) else {}  #71 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def parser(param: _inspect.Parameter) -> FieldParser[T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(fromField)(hints.get(param.name, T.Any))  #73 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parser, None, lambda: {"_inspect": lambda: _inspect, "FieldParser": lambda: FieldParser, "T": lambda: T})  #73 (line in Coconut source)


    several = [parser(param) for param in params if param.kind == param.VAR_POSITIONAL]  #75 (line in Coconut source)
    one_each = [  #76 (line in Coconut source)
        parser(param) for param in params  #77 (line in Coconut source)
        if param.kind in (param.POSITIONAL_ONLY, param.POSITIONAL_OR_KEYWORD) and param.default is param.empty]  #78 (line in Coconut source)
    return one_each, several[0] if several else None  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parameters)  #68 (line in Coconut source)


def _evaluated(  #83 (line in Coconut source)
    func: Function, parsers: T.List[FieldParser[T.Any]], rest: _coconut.typing.Optional[FieldParser[T.Any]], *args: T.Any,  #84 (line in Coconut source)
    ) -> T.Any:  #85 (line in Coconut source)
    """What SQLite gets from calling func."""  #86 (line in Coconut source)
    try:  #87 (line in Coconut source)
        result = func(*[  #88 (line in Coconut source)
            _converted(parser, x, i) for i, (parser, x) in enumerate(zip([*parsers, *[rest,] * len(args)], args))])  #89 (line in Coconut source)
        return fromSQLData(toField(unIO(result) if (isinstance)(result, IO) else result))  #91 (line in Coconut source)
    except Exception:  #92 (line in Coconut source)
        return None  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluated)  #83 (line in Coconut source)


def _converted(parser: T.Any, x: T.Any, i: int) -> T.Any:  #96 (line in Coconut source)
    _coconut_case_match_to_0 = parser(Field(_sql_data(x), i))  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
        y = _coconut_sentinel  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Ok):  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        y = _coconut_match_set_name_y  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return y  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #100 (line in Coconut source)
            errors = _coconut_sentinel  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Errors):  #100 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0:  #100 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            raise ManyErrors(errors)  #101 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Ok, 1)[0] or Ok) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #97 (line in Coconut source)
                _coconut.match_already_handled()  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #97 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #96 (line in Coconut source)


__all__ = [  #104 (line in Coconut source)
    "Function",  #105 (line in Coconut source)
    "createFunction",  #106 (line in Coconut source)
    "deleteFunction"]  #107 (line in Coconut source)
