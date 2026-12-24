#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2844d497

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/base/rows.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Rows of a database, as values of a type: what Database.SQLite.Simple and
Database.PostgreSQL.Simple share, which is which columns make up a type.
What a column is, and how one is converted, is up to each of them, in a
Dialect.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
from collections import abc as _abc  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import noInstance  #11 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.newtype import Wrapper  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.ok import Errors  #15 (line in Coconut source)
from prelude.base.ok import ManyErrors  #15 (line in Coconut source)
from prelude.base.ok import Ok  #15 (line in Coconut source)
from prelude.base.ok import Result  #15 (line in Coconut source)
from prelude.util import _union_variants  #16 (line in Coconut source)
from prelude.util import field_types  #16 (line in Coconut source)
from prelude.util import type_parts  #16 (line in Coconut source)


# Types:


def _is_subclass(origin: T.Any, cls: T.Any) -> bool:  #22 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, cls))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #22 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _name_of(tp: T.Any) -> str:  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace(  #27 (line in Coconut source)
            "typing.", "")  #28 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #27 (line in Coconut source)
        if _coconut_tail_operand_0:  #27 (line in Coconut source)
            return _coconut_tail_operand_0  #27 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)(  #27 (line in Coconut source)
            "typing.", "")  #28 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_of)  #27 (line in Coconut source)


def _variants(origin: T.Any) -> T.List[T.Any]:  #32 (line in Coconut source)
    return list(_union_variants(origin)) or ([origin,] if (hasattr)(origin, "_fields") else [])  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #32 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #36 (line in Coconut source)
    return (  #37 (line in Coconut source)
        (isinstance)(origin, type)  #38 (line in Coconut source)
        and bool(_variants(origin))  #39 (line in Coconut source)
        and all((tp._fields == () for tp in _variants(origin))))  #40 (line in Coconut source)


# Parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #36 (line in Coconut source)


class ColumnOutOfBounds(Exception):  #47 (line in Coconut source)
    """
    newtype ColumnOutOfBounds = ColumnOutOfBounds { errorColumnIndex :: Int }
    """  #50 (line in Coconut source)
    @property  #51 (line in Coconut source)
    def errorColumnIndex(self) -> int:  #52 (line in Coconut source)
        return self.args[0]  #52 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #52 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, int], Result[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('run',)  #55 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]') -> 'RowParser[_coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.NamedTuple("RowParser", [("run", '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class RowParser(_coconut_data_fields_RowParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
    """
    newtype RowParser a
    -- a Monad and an Alternative that takes columns from the left of a row;
    --  run gives the result with the index of the next column
    """  #60 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('run',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        run: _coconut.typing.Callable[[T.Any, int], Result[T.Any]]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RowParser[_coconut_typevar_B_0]:  #62 (line in Coconut source)
        return RowParser(lambda _, i: Ok((x, i)))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __fail__(msg: str) -> RowParser[T.Any]:  # type: ignore  #65 (line in Coconut source)
        return RowParser(lambda _, _i: Result.__fail__(msg))  # type: ignore  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __empty__() -> RowParser[T.Any]:  #68 (line in Coconut source)
        return RowParser(lambda _, _i: Errors([]))  #68 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RowParser[_coconut_typevar_B_1]:  #70 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                try: i = _coconut_lambda_locals_0['i'] if 'i' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #71 (line in Coconut source)
                except _coconut.NameError: pass  #71 (line in Coconut source)
                try: row = _coconut_lambda_locals_0['row'] if 'row' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #71 (line in Coconut source)
                except _coconut.NameError: pass  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #71 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)
                    if TYPE_CHECKING:  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #71 (line in Coconut source)
                        x = _coconut_sentinel  #71 (line in Coconut source)
                        j = _coconut_sentinel  #71 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #71 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #71 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #71 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #71 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_0 = True  #71 (line in Coconut source)
                    if _coconut_match_check_0:  #71 (line in Coconut source)
                        x = _coconut_match_set_name_x  #71 (line in Coconut source)
                        j = _coconut_match_set_name_j  #71 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #71 (line in Coconut source)
                        raise _coconut_FunctionMatchError('RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)
                    return (func(x), j)  #71 (line in Coconut source)

            return _coconut_lambda_0  #71 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #71 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RowParser[_coconut_typevar_B_2]]) -> RowParser[_coconut_typevar_B_2]:  #73 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #74 (line in Coconut source)
            else:  #73 (line in Coconut source)
                try: i = _coconut_lambda_locals_1['i'] if 'i' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #73 (line in Coconut source)
                except _coconut.NameError: pass  #73 (line in Coconut source)
                try: row = _coconut_lambda_locals_1['row'] if 'row' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #73 (line in Coconut source)
                except _coconut.NameError: pass  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
            else:  #73 (line in Coconut source)
                @_coconut_tco  #73 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #73 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
                    _coconut_match_check_1 = False  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #73 (line in Coconut source)
                        x = _coconut_sentinel  #73 (line in Coconut source)
                        j = _coconut_sentinel  #73 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #73 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #73 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_1 = True  #73 (line in Coconut source)
                    if _coconut_match_check_1:  #73 (line in Coconut source)
                        x = _coconut_match_set_name_x  #73 (line in Coconut source)
                        j = _coconut_match_set_name_j  #73 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #73 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
                    return _coconut_tail_call_of(((asTypeOf)(func(x), self)).run)(row, j)  #74 (line in Coconut source)

            return _coconut_lambda_1  #73 (line in Coconut source)
        return RowParser(  #73 (line in Coconut source)
            lambda row, i: self.run(row, i).__bind__(((lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #74 (line in Coconut source)


    def __alt__(self, other: RowParser[_coconut_typevar_B_3]) -> RowParser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #77 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__alt__(other.run(row, i)))  #78 (line in Coconut source)


    def __repr__(self) -> str:  #80 (line in Coconut source)
        return "<RowParser>"  #80 (line in Coconut source)


#: numFieldsRemaining :: RowParser Int

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #80 (line in Coconut source)

numFieldsRemaining: RowParser[int] = RowParser(lambda row, i: Ok((len(row) - i, i)))  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


# What differs between databases:


class Dialect():  #90 (line in Coconut source)
    """
    How a database's columns are values. A row is anything with a length, and
    slices that are lists of columns.
    """  #94 (line in Coconut source)
#: methods with which a type says how it's a column or a row itself
    from_field = "__fromField__"  #96 (line in Coconut source)
    from_row = "__fromRow__"  #97 (line in Coconut source)
    to_field = "__toField__"  #98 (line in Coconut source)
    to_row = "__toRow__"  #99 (line in Coconut source)

#: whether a list within a row is one column, rather than all that are left
    has_arrays = False  #102 (line in Coconut source)

#: tuples that are one column
    scalars: T.Tuple[T.Any, ...] = ()  #105 (line in Coconut source)

    def column(self, origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #107 (line in Coconut source)
        """A parser of the next column, as a type."""  #108 (line in Coconut source)
        raise NotImplementedError()  #109 (line in Coconut source)


    def is_null(self, column: T.Any) -> bool:  #111 (line in Coconut source)
        raise NotImplementedError()  #112 (line in Coconut source)


    def to_column(self, x: T.Any) -> T.Any:  #114 (line in Coconut source)
        """What a value is as a parameter."""  #115 (line in Coconut source)
        raise NotImplementedError()  #116 (line in Coconut source)


    def unknown_error(self) -> Exception:  #118 (line in Coconut source)
        """The exception for a parser that failed without saying why."""  #119 (line in Coconut source)
        raise NotImplementedError()  #120 (line in Coconut source)


    def mismatch(self, row: T.Any, slots: int) -> Exception:  #122 (line in Coconut source)
        """The exception for a row that doesn't have as many columns as its type."""  #123 (line in Coconut source)
        raise NotImplementedError()  #124 (line in Coconut source)


# Rows as values:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def row_parser(db: Dialect, tp: T.Any, is_nested: bool=False) -> RowParser[T.Any]:  #130 (line in Coconut source)
    """
    A parser of a type from its columns; within another type, a list is only
    one column if the database has those.
    """  #134 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #136 (line in Coconut source)


    return _coconut_tail_call_of(_row_parser)(db, _coconut_where_origin_0, _coconut_where_args_0, is_nested)  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_parser)  #130 (line in Coconut source)


_LISTS = (list, _abc.Sequence, _abc.Iterable)  #139 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _row_parser(db: Dialect, origin: T.Any, args: T.Tuple[T.Any, ...], is_nested: bool) -> RowParser[T.Any]:  #142 (line in Coconut source)

        _coconut_case_origin_0 = origin  #149 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, db.from_row):  #153 (line in Coconut source)
            return method(_coconut_case_origin_0, db.from_row)(*args)  #154 (line in Coconut source)
        if _coconut.isinstance(is_nested, _coconut.bool) and is_nested is True:  #159 (line in Coconut source)
            _coconut_case_origin_1 = _coconut_sentinel  #155 (line in Coconut source)
            if db.has_arrays and _is_list(_coconut_case_origin_1, args):  #159 (line in Coconut source)
                return db.column(_coconut_case_origin_1, args)  #160 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #161 (line in Coconut source)
        if _coconut_case_origin_2 in (T.Any, object):  #161 (line in Coconut source)
            return _rest(db, T.Any, tuple)  #161 (line in Coconut source)
        _coconut_case_item_0 = origin  #162 (line in Coconut source)
        _coconut_case_item_1 = args  #162 (line in Coconut source)
        if _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #162 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 0 or _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 2)  #162 (line in Coconut source)
            return _rest(  #162 (line in Coconut source)
                db, _coconut_case_args_0[0] if _coconut_case_args_0 else T.Any, tuple)  #163 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #165 (line in Coconut source)
        if _coconut_case_origin_3 in _LISTS:  #165 (line in Coconut source)
            return _rest(  #165 (line in Coconut source)
                db, args[0] if args else T.Any, list)  #166 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #168 (line in Coconut source)
        if _is_row(db, _coconut_case_origin_4):  #168 (line in Coconut source)
            return _sequence(  #168 (line in Coconut source)
                [row_parser(db, tp, True) for tp in _parts(_coconut_case_origin_4, args)],  #169 (line in Coconut source)
                tuple if _coconut_case_origin_4 is tuple else (lambda xs: _coconut_case_origin_4(*xs)))  #170 (line in Coconut source)
        _coconut_case_item_2 = args  #172 (line in Coconut source)
        if _coconut.bool():  #172 (line in Coconut source)
            _coconut_case_db_0 = _coconut_case_origin_5 = _coconut_sentinel  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #172 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #172 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            if _coconut_case_origin_5 is Maybe and _is_row(_coconut_case_db_0, type_parts(_coconut_case_tp_0)[0]):  #176 (line in Coconut source)
                return _unless_null(_coconut_case_db_0, _width(_coconut_case_db_0, _coconut_case_tp_0), row_parser(_coconut_case_db_0, _coconut_case_tp_0, True))  #177 (line in Coconut source)
        _coconut_case_db_1 = _coconut_case_origin_6 = _coconut_case_args_1 = _coconut_sentinel  #178 (line in Coconut source)
        return _coconut_case_db_1.column(_coconut_case_origin_6, _coconut_case_args_1)  #178 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('4 db, origin, args, is_nested', {"db": 'Dialect', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "is_nested": 'bool', "return": 'RowParser[T.Any]'})  #143 (line in Coconut source)
    def _row_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #149 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                db = _coconut_match_set_name_db  #149 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #149 (line in Coconut source)
                args = _coconut_match_set_name_args  #149 (line in Coconut source)
                if (defines)(origin, db.from_row):  #153 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, db.from_row))(*args)  #154 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut_match_check_2 = False  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                if _coconut_match_args[3] is True:  #155 (line in Coconut source)
                    _coconut_match_set_name_db = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #155 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                db = _coconut_match_set_name_db  #155 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #155 (line in Coconut source)
                args = _coconut_match_set_name_args  #155 (line in Coconut source)
                if db.has_arrays and _is_list(origin, args):  #159 (line in Coconut source)

                    return _coconut_tail_call_of(db.column)(origin, args)  #160 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_2 = False  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                db = _coconut_match_set_name_db  #161 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #161 (line in Coconut source)
                if origin in (T.Any, object):  #161 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(db, T.Any, tuple)  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_2 = False  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #162 (line in Coconut source)
                    _coconut_match_set_name_db = _coconut_match_args[0]  #162 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #162 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
            _coconut_match_temp_3 = False  #162 (line in Coconut source)
            _coconut_match_temp_4 = False  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                _coconut_match_check_2 = False  #162 (line in Coconut source)
                if not _coconut_match_check_2:  #162 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #162 (line in Coconut source)
                        _coconut_match_temp_3 = True  #162 (line in Coconut source)

                if not _coconut_match_check_2:  #162 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_2  #162 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[1] == ...):  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #162 (line in Coconut source)
                        _coconut_match_temp_4 = True  #162 (line in Coconut source)


            if _coconut_match_check_2:  #162 (line in Coconut source)
                db = _coconut_match_set_name_db  #162 (line in Coconut source)
                args = _coconut_match_set_name_args  #162 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (_coconut_match_temp_3 or _coconut_match_temp_4):  #162 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(  #162 (line in Coconut source)
                    db, args[0] if args else T.Any, tuple)  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #165 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #165 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                db = _coconut_match_set_name_db  #165 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #165 (line in Coconut source)
                args = _coconut_match_set_name_args  #165 (line in Coconut source)
                if origin in _LISTS:  #165 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(  #165 (line in Coconut source)
                        db, args[0] if args else T.Any, list)  #166 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_2 = False  #165 (line in Coconut source)

        if not _coconut_match_check_2:  #168 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_match_check_2:  #168 (line in Coconut source)
                db = _coconut_match_set_name_db  #168 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #168 (line in Coconut source)
                args = _coconut_match_set_name_args  #168 (line in Coconut source)
                if _is_row(db, origin):  #168 (line in Coconut source)

                    return _coconut_tail_call_of(_sequence)(  #168 (line in Coconut source)
                        [row_parser(db, tp, True) for tp in _parts(origin, args)],  #169 (line in Coconut source)
                        tuple if origin is tuple else (lambda xs: origin(*xs)))  #170 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_2 = False  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 1):  #172 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6[0]  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                db = _coconut_match_set_name_db  #172 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #172 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #172 (line in Coconut source)
                if origin is Maybe and _is_row(db, type_parts(tp)[0]):  #176 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #172 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                    return _coconut_tail_call_of(_unless_null)(db, _width(db, tp), row_parser(db, tp, True))  #177 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_2 = False  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #178 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                db = _coconut_match_set_name_db  #178 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #178 (line in Coconut source)
                args = _coconut_match_set_name_args  #178 (line in Coconut source)

                return _coconut_tail_call_of(db.column)(origin, args)  #178 (line in Coconut source)



        if _coconut_match_check_2 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_parser:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




def _is_list(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #181 (line in Coconut source)
    return origin in _LISTS or origin is tuple and args[1:] == (...,)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #181 (line in Coconut source)


def _is_row(db: Dialect, origin: T.Any) -> bool:  #185 (line in Coconut source)
    """Whether a type has several columns, going by its fields."""  #186 (line in Coconut source)
    return origin is tuple or (  #187 (line in Coconut source)
        (hasattr)(origin, "_fields") and  #188 (line in Coconut source)
        not (defines)(origin, db.from_field) and  #189 (line in Coconut source)
        not (_is_subclass)(origin, (Just, Wrapper, *db.scalars))  #190 (line in Coconut source)
        and not _is_enumeration(origin))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #185 (line in Coconut source)


def _parts(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #195 (line in Coconut source)
    return list(args) if origin is tuple else list(field_types(origin, args).values())  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #195 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _width(db: Dialect, tp: T.Any) -> int:  #199 (line in Coconut source)
    """How many columns a type has."""  #200 (line in Coconut source)
    while True:  #199 (line in Coconut source)
        origin, args = type_parts(tp)  #201 (line in Coconut source)
        if db.has_arrays and _is_list(origin, args):  #202 (line in Coconut source)
            return 1  #203 (line in Coconut source)
        if (  #204 (line in Coconut source)
            (defines)(origin, db.from_row)  #205 (line in Coconut source)
            or origin in (list, T.Any)  #206 (line in Coconut source)
            or (origin is tuple and (not args or args[-1] is ...))):  #207 (line in Coconut source)
            raise TypeError(  #209 (line in Coconut source)
                f"no FromRow instance for Maybe[{_name_of(origin)}], whose columns can't be counted")  #210 (line in Coconut source)
        if origin is Maybe and args:  #212 (line in Coconut source)
            try:  #213 (line in Coconut source)
                _coconut_tre_check_0 = _width is _coconut_recursive_func_0  #213 (line in Coconut source)
            except _coconut.NameError:  #213 (line in Coconut source)
                _coconut_tre_check_0 = False  #213 (line in Coconut source)
            if _coconut_tre_check_0:  #213 (line in Coconut source)
                (db, tp,) = (db, args[0],)  #213 (line in Coconut source)
                continue  #213 (line in Coconut source)
            else:  #213 (line in Coconut source)
                return _coconut_tail_call_of(_width)(db, args[0])  #213 (line in Coconut source)

        return sum(map(_coconut_partial(_width, db), _parts(origin, args))) if _is_row(db, origin) else 1  #214 (line in Coconut source)
        return None  #199 (line in Coconut source)


_coconut_recursive_func_0 = _width  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #199 (line in Coconut source)


def _sequence(  #217 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #218 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], T.Any]  #219 (line in Coconut source)
    ) -> RowParser[T.Any]:  #220 (line in Coconut source)
    """Each of parsers in turn."""  #221 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            try: i = _coconut_lambda_locals_2['i'] if 'i' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #222 (line in Coconut source)
            except _coconut.NameError: pass  #222 (line in Coconut source)
            try: row = _coconut_lambda_locals_2['row'] if 'row' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #222 (line in Coconut source)
            except _coconut.NameError: pass  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #222 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
                _coconut_match_check_3 = False  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #222 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #222 (line in Coconut source)
                    xs = _coconut_sentinel  #222 (line in Coconut source)
                    j = _coconut_sentinel  #222 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #222 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #222 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #222 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_7[1]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_3 = True  #222 (line in Coconut source)
                if _coconut_match_check_3:  #222 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #222 (line in Coconut source)
                    j = _coconut_match_set_name_j  #222 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #222 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)
                if _coconut_match_check_3 is False:  #222 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)
                return (make(xs), j)  #222 (line in Coconut source)

        return _coconut_lambda_2  #222 (line in Coconut source)
    return RowParser(lambda row, i: (fmap)(((lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), _in_turn(parsers, row, i, ())))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _in_turn(  #225 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #226 (line in Coconut source)
    row: T.Any,  #227 (line in Coconut source)
    i: int,  #228 (line in Coconut source)
    done: T.Tuple[T.Any, ...]  #229 (line in Coconut source)
    ) -> Result[T.Any]:  #230 (line in Coconut source)
    while True:  #225 (line in Coconut source)
        if len(done) == len(parsers):  #231 (line in Coconut source)
            return _coconut_tail_call_of(Ok)((done, i))  #232 (line in Coconut source)
        _coconut_case_match_to_0 = parsers[len(done)].run(row, i)  #233 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #234 (line in Coconut source)
            x = _coconut_sentinel  #234 (line in Coconut source)
            j = _coconut_sentinel  #234 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ok):  #234 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #234 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #234 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #234 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_9[1]  #234 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #234 (line in Coconut source)
        if _coconut_case_match_check_0:  #234 (line in Coconut source)
            x = _coconut_match_set_name_x  #234 (line in Coconut source)
            j = _coconut_match_set_name_j  #234 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #234 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, j)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
            try:  #235 (line in Coconut source)
                _coconut_tre_check_0 = _in_turn is _coconut_recursive_func_1  #235 (line in Coconut source)
            except _coconut.NameError:  #235 (line in Coconut source)
                _coconut_tre_check_0 = False  #235 (line in Coconut source)
            if _coconut_tre_check_0:  #235 (line in Coconut source)
                (parsers, row, i, done,) = (parsers, row, j, (*done, x),)  #235 (line in Coconut source)
                continue  #235 (line in Coconut source)
            else:  #235 (line in Coconut source)
                return _coconut_tail_call_of(_in_turn)(parsers, row, j, (*done, x))  #235 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
            errors = _coconut_case_match_to_0  #236 (line in Coconut source)
            return errors  #237 (line in Coconut source)
        return None  #225 (line in Coconut source)

_coconut_recursive_func_1 = _in_turn  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #225 (line in Coconut source)


def _rest(db: Dialect, tp: T.Any, make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #240 (line in Coconut source)
    """The columns that are left, all as a tp."""  #241 (line in Coconut source)
    one = db.column(*type_parts(tp))  #242 (line in Coconut source)
    return RowParser(lambda row, i: _sequence([one,] * (len(row) - i), make).run(row, i))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #240 (line in Coconut source)


def _unless_null(db: Dialect, width: int, parser: RowParser[T.Any]) -> RowParser[T.Any]:  #246 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #247 (line in Coconut source)
        else:  #247 (line in Coconut source)
            try: i = _coconut_lambda_locals_3['i'] if 'i' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #247 (line in Coconut source)
            except _coconut.NameError: pass  #247 (line in Coconut source)
            try: row = _coconut_lambda_locals_3['row'] if 'row' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #247 (line in Coconut source)
            except _coconut.NameError: pass  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #249 (line in Coconut source)
        else:  #247 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #247 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
                _coconut_match_check_4 = False  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #247 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #247 (line in Coconut source)
                    x = _coconut_sentinel  #247 (line in Coconut source)
                    j = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
                if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #247 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #247 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #247 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_10[1]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_4 = True  #247 (line in Coconut source)
                if _coconut_match_check_4:  #247 (line in Coconut source)
                    x = _coconut_match_set_name_x  #247 (line in Coconut source)
                    j = _coconut_match_set_name_j  #247 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #247 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)
                if _coconut_match_check_4 is False:  #247 (line in Coconut source)
                    raise _coconut_FunctionMatchError('else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
                return (Just(x), j)  #249 (line in Coconut source)

        return _coconut_lambda_3  #247 (line in Coconut source)
    return RowParser(lambda row, i: (  #247 (line in Coconut source)
        Ok((nothing, i + width)) if all(map(db.is_null, row[i:i + width])) and i + width <= len(row)  #248 (line in Coconut source)
        else (fmap)(((lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), parser.run(row, i))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #246 (line in Coconut source)


def convert_row(db: Dialect, parser: RowParser[T.Any], row: T.Any) -> T.Any:  #253 (line in Coconut source)
    """What parser makes of a whole row, or an exception."""  #254 (line in Coconut source)
    _coconut_case_match_to_1 = parser.run(row, 0)  #255 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #256 (line in Coconut source)
    if TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #256 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #256 (line in Coconut source)
        _coconut_match_set_name_used = _coconut_sentinel  #256 (line in Coconut source)
        x = _coconut_sentinel  #256 (line in Coconut source)
        used = _coconut_sentinel  #256 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Ok):  #256 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #256 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #256 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #256 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #256 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_12[1]  #256 (line in Coconut source)
                _coconut_case_match_check_1 = True  #256 (line in Coconut source)
    if _coconut_case_match_check_1:  #256 (line in Coconut source)
        x = _coconut_match_set_name_x  #256 (line in Coconut source)
        used = _coconut_match_set_name_used  #256 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #256 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, used)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
        if used != len(row):  #257 (line in Coconut source)
            raise db.mismatch(row, used)  #258 (line in Coconut source)
        return x  #259 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #260 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #260 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #260 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #260 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 0):  #260 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #260 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #260 (line in Coconut source)
            raise db.unknown_error()  #261 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #262 (line in Coconut source)
        if not TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Errors)  #262 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #262 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #262 (line in Coconut source)
                exc = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #262 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #262 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #262 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 1):  #262 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_16[0]  #262 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #262 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, ColumnOutOfBounds):  #262 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, ColumnOutOfBounds, 'ColumnOutOfBounds', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #262 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_case_match_check_1:  #262 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #262 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #262 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([ColumnOutOfBounds() as exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #262 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #262 (line in Coconut source)
            raise db.mismatch(row, exc.errorColumnIndex)  #263 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #264 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #264 (line in Coconut source)
                exc = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #264 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #264 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #264 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 1):  #264 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_20[0]  #264 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #264 (line in Coconut source)
            if _coconut_case_match_check_1:  #264 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #264 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #264 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #264 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #264 (line in Coconut source)
            raise exc  #265 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #266 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #266 (line in Coconut source)
                errors = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #266 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #266 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_21[0]  #266 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #266 (line in Coconut source)
            if _coconut_case_match_check_1:  #266 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #266 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #266 (line in Coconut source)
            raise ManyErrors(errors)  #267 (line in Coconut source)


# Values as rows:


    if _coconut_case_match_check_1 is False:  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #255 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #255 (line in Coconut source)
                _coconut.match_already_handled()  #255 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Ok, 1)[0] or Ok):  #255 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #255 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Ok)(_coconut_case_match_to_1)[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #255 (line in Coconut source)
                    _coconut.match_already_handled()  #255 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #255 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #255 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert_row)  #253 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def to_row(db: Dialect, x: T.Any) -> T.List[T.Any]:  #273 (line in Coconut source)
        """The parameters that a value is."""  #273 (line in Coconut source)

        _coconut_case_x_0 = x  #276 (line in Coconut source)
        if (defines)(_coconut_case_x_0, db.to_row):  #276 (line in Coconut source)
            return list(method(_coconut_case_x_0, db.to_row)())  #276 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #277 (line in Coconut source)
        if _is_row_value(db, _coconut_case_x_1):  #277 (line in Coconut source)
            return [column for field in tuple.__iter__(_coconut_case_x_1) for column in _columns(db, field)]  #278 (line in Coconut source)
        if _coconut.isinstance(x, list):  #282 (line in Coconut source)
            _coconut_case_db_2 = _coconut_case_x_2 = _coconut_sentinel  #280 (line in Coconut source)
            return ((list)((map)(_coconut_case_db_2.to_column, _coconut_case_x_2)))  #282 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #285 (line in Coconut source)
        return noInstance("ToRow", _coconut_case_x_3)  #285 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 db, x', {"db": 'Dialect', "x": 'T.Any', "return": 'T.List[T.Any]'})  #274 (line in Coconut source)
    def to_row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """The parameters that a value is."""  #273 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_5:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #276 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_22  #276 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_5 = True  #276 (line in Coconut source)
            if _coconut_match_check_5:  #276 (line in Coconut source)
                db = _coconut_match_set_name_db  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)
                if (defines)(x, db.to_row):  #276 (line in Coconut source)

                    return list(method(x, db.to_row)())  #276 (line in Coconut source)
                else:  #276 (line in Coconut source)
                    _coconut_match_check_5 = False  #276 (line in Coconut source)

        if not _coconut_match_check_5:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #277 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_24  #277 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_5 = True  #277 (line in Coconut source)
            if _coconut_match_check_5:  #277 (line in Coconut source)
                db = _coconut_match_set_name_db  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)
                if _is_row_value(db, x):  #277 (line in Coconut source)

                    return [column for field in tuple.__iter__(x) for column in _columns(db, field)]  #278 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_5 = False  #277 (line in Coconut source)

        if not _coconut_match_check_5:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #280 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_26  #280 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, list):  #280 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_5 = True  #280 (line in Coconut source)
            if _coconut_match_check_5:  #280 (line in Coconut source)
                db = _coconut_match_set_name_db  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)

                return ((list)((map)(db.to_column, x)))  #282 (line in Coconut source)

        if not _coconut_match_check_5:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToRow", x)  #285 (line in Coconut source)



        if _coconut_match_check_5 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def to_row:', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def _columns(db: Dialect, x: T.Any) -> T.List[T.Any]:  #288 (line in Coconut source)
    if (defines)(x, db.to_row) or _is_field_row(db, x):  #289 (line in Coconut source)
        return _coconut_tail_call_of(to_row)(db, x)  #289 (line in Coconut source)
    return [db.to_column(x),]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #288 (line in Coconut source)


def _is_field_row(db: Dialect, x: T.Any) -> bool:  #293 (line in Coconut source)
    return (_is_row_value(db, x)  #294 (line in Coconut source)
        and not (isinstance)(x, Wrapper)  #295 (line in Coconut source)
        and getattr(x, "_fields", None) != ())  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_field_row)  #293 (line in Coconut source)


def _is_row_value(db: Dialect, x: T.Any) -> bool:  #300 (line in Coconut source)
    """Whether x is a tuple or data type that isn't itself one column."""  #301 (line in Coconut source)
    return (  #302 (line in Coconut source)
        (isinstance)(x, tuple) and  #303 (line in Coconut source)
        not (isinstance)(x, (Just, Nothing, *db.scalars)) and  #304 (line in Coconut source)
        not (defines)(x, db.to_field))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row_value)  #300 (line in Coconut source)


__all__ = [  #309 (line in Coconut source)
    "ColumnOutOfBounds",  #310 (line in Coconut source)
    "RowParser",  #311 (line in Coconut source)
    "numFieldsRemaining",  #312 (line in Coconut source)
    "Dialect",  #313 (line in Coconut source)
    "row_parser",  #314 (line in Coconut source)
    "convert_row",  #315 (line in Coconut source)
    "to_row"]  #316 (line in Coconut source)
