#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd107b8d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Errors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Errors: SqlErrors for which there's something to
do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import catch  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SomePostgreSqlException  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SqlError  #13 (line in Coconut source)


class ConstraintViolation(SomePostgreSqlException):  #16 (line in Coconut source)
    """
    data ConstraintViolation = NotNullViolation ByteString | ForeignKeyViolation ByteString ByteString
                             | UniqueViolation ByteString | CheckViolation ByteString ByteString
                             | ExclusionViolation ByteString
    -- a row that a constraint doesn't allow
    """  #22 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #24 (line in Coconut source)
        return type(self) is type(other) and self.args == T.cast(T.Any, other).args  #25 (line in Coconut source)


    def __hash__(self) -> int:  #27 (line in Coconut source)
        return hash(self.args)  #27 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #27 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)

class NotNullViolation(ConstraintViolation):  #30 (line in Coconut source)
    """Of a column."""  #31 (line in Coconut source)


class ForeignKeyViolation(ConstraintViolation):  #34 (line in Coconut source)
    """Of a table and a constraint."""  #35 (line in Coconut source)


class UniqueViolation(ConstraintViolation):  #38 (line in Coconut source)
    """Of a constraint."""  #39 (line in Coconut source)


class CheckViolation(ConstraintViolation):  #42 (line in Coconut source)
    """Of a table and a constraint."""  #43 (line in Coconut source)


class ExclusionViolation(ConstraintViolation):  #46 (line in Coconut source)
    """Of a constraint."""  #47 (line in Coconut source)


_COLUMN, _TABLE, _CONSTRAINT = b"c", b"t", b"n"  #50 (line in Coconut source)

#: the violation that each sqlState is, and what's said about it
_VIOLATIONS: dict[str, (_coconut.typing.Tuple[_coconut.typing.Callable[..., ConstraintViolation], T.List[bytes]])] = {  #53 (line in Coconut source)
    "23502": (NotNullViolation, [_COLUMN,]),  #54 (line in Coconut source)
    "23503": (ForeignKeyViolation, [_TABLE, _CONSTRAINT]),  #55 (line in Coconut source)
    "23505": (UniqueViolation, [_CONSTRAINT,]),  #56 (line in Coconut source)
    "23514": (CheckViolation, [_TABLE, _CONSTRAINT]),  #57 (line in Coconut source)
    "23P01": (ExclusionViolation, [_CONSTRAINT,])}  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)

_QUOTED = _re.compile(r'"((?:[^"\\]|\\.)*)"')  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def constraintViolation(err: SqlError) -> Maybe[ConstraintViolation]:  #64 (line in Coconut source)
    """
    constraintViolation :: SqlError -> Maybe ConstraintViolation
    -- which constraint an error is about, as strs
    """  #68 (line in Coconut source)
    if err.sqlState not in _VIOLATIONS:  #69 (line in Coconut source)
        return nothing  #70 (line in Coconut source)
    make, parts = _VIOLATIONS[err.sqlState]  #71 (line in Coconut source)
    said = [err.diagnostics.get(part, b"").decode("utf-8", "replace") for part in parts]  #72 (line in Coconut source)
    # (which all servers since 9.3 say; the names are in the message too, in quotes)
    names = said if all(said) else _QUOTED.findall(err.sqlErrorMsg)[:len(parts)]  #74 (line in Coconut source)
    if len(names) == len(parts):  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(make(*names))  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constraintViolation)  #64 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def constraintViolationE(err: SqlError) -> Maybe[(_coconut.typing.Tuple[SqlError, ConstraintViolation])]:  #78 (line in Coconut source)
    """
    constraintViolationE :: SqlError -> Maybe (SqlError, ConstraintViolation)
    -- for catchJust, which is given the error too
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda violation: (err, violation), constraintViolation(err))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constraintViolationE)  #78 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def catchViolation(  #86 (line in Coconut source)
    handler: _coconut.typing.Callable[[SqlError, ConstraintViolation], IO[_coconut_typevar_A_0]],  #87 (line in Coconut source)
    action: IO[_coconut_typevar_A_0]  #88 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    catchViolation :: (SqlError -> ConstraintViolation -> IO a) -> IO a -> IO a
    -- any other error is thrown again
    """  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _coconut_lambda_0(err: SqlError):  #97 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #97 (line in Coconut source)
                    throwIO(err), _coconut_partial(handler, err), constraintViolation(err))  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #94 (line in Coconut source)
            lambda: {"SqlError": lambda: SqlError})  #97 (line in Coconut source)



    return _coconut_tail_call_of(catch)(  #94 (line in Coconut source)
        action,  #95 (line in Coconut source)
        (_coconut_lambda_0))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchViolation)  #86 (line in Coconut source)


def isSerializationError(err: SqlError) -> bool:  #104 (line in Coconut source)
    """
    isSerializationError :: SqlError -> Bool
    -- from a transaction that should be tried again
    """  #108 (line in Coconut source)
    return err.sqlState == "40001"  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSerializationError)  #104 (line in Coconut source)


def isNoActiveTransactionError(err: SqlError) -> bool:  #112 (line in Coconut source)
    """
    isNoActiveTransactionError :: SqlError -> Bool
    """  #115 (line in Coconut source)
    return err.sqlState == "25P01"  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNoActiveTransactionError)  #112 (line in Coconut source)


def isFailedTransactionError(err: SqlError) -> bool:  #119 (line in Coconut source)
    """
    isFailedTransactionError :: SqlError -> Bool
    -- from anything in a transaction that something has already gone wrong in
    """  #123 (line in Coconut source)
    return err.sqlState == "25P02"  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFailedTransactionError)  #119 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "ConstraintViolation",  #128 (line in Coconut source)
    "NotNullViolation",  #129 (line in Coconut source)
    "ForeignKeyViolation",  #130 (line in Coconut source)
    "UniqueViolation",  #131 (line in Coconut source)
    "CheckViolation",  #132 (line in Coconut source)
    "ExclusionViolation",  #133 (line in Coconut source)
    "constraintViolation",  #134 (line in Coconut source)
    "constraintViolationE",  #135 (line in Coconut source)
    "catchViolation",  #136 (line in Coconut source)
    "isSerializationError",  #137 (line in Coconut source)
    "isNoActiveTransactionError",  #138 (line in Coconut source)
    "isFailedTransactionError"]  #139 (line in Coconut source)
