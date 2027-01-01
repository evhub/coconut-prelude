#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f01a712

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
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
    return ((_coconut.isinstance)(origin, type) and (issubclass)(origin, cls))  #23 (line in Coconut source)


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
    return ((_coconut.isinstance)(origin, type)  #37 (line in Coconut source)
        and bool(_variants(origin))  #38 (line in Coconut source)
        and all((tp._fields == () for tp in _variants(origin))))  #39 (line in Coconut source)


# Parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #36 (line in Coconut source)


class ColumnOutOfBounds(Exception):  #46 (line in Coconut source)
    """
    newtype ColumnOutOfBounds = ColumnOutOfBounds { errorColumnIndex :: Int }
    """  #49 (line in Coconut source)
    @property  #50 (line in Coconut source)
    def errorColumnIndex(self) -> int:  #51 (line in Coconut source)
        return self.args[0]  #51 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #51 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, int], Result[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __match_args__ = ('run',)  #54 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]') -> 'RowParser[_coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.NamedTuple("RowParser", [("run", '_coconut.typing.Callable[[T.Any, int], Result[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class RowParser(_coconut_data_fields_RowParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    """
    newtype RowParser a
    -- a Monad and an Alternative that takes columns from the left of a row;
    --  run gives the result with the index of the next column
    """  #59 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('run',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        run: _coconut.typing.Callable[[T.Any, int], Result[T.Any]]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #54 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #54 (line in Coconut source)
        __iter_getitem__ = None  #54 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RowParser[_coconut_typevar_B_0]:  #61 (line in Coconut source)
        return RowParser(lambda _, i: Ok((x, i)))  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    def __fail__(msg: str) -> RowParser[T.Any]:  # type: ignore  #64 (line in Coconut source)
        return RowParser(lambda _, _i: Result.__fail__(msg))  # type: ignore  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __empty__() -> RowParser[T.Any]:  #67 (line in Coconut source)
        return RowParser(lambda _, _i: Errors([]))  #67 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RowParser[_coconut_typevar_B_1]:  #69 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                try: i = _coconut_lambda_locals_0['i'] if 'i' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #70 (line in Coconut source)
                except _coconut.NameError: pass  #70 (line in Coconut source)
                try: row = _coconut_lambda_locals_0['row'] if 'row' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #70 (line in Coconut source)
                except _coconut.NameError: pass  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #70 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #70 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut.unmatched  #70 (line in Coconut source)
                        x = _coconut.unmatched  #70 (line in Coconut source)
                        j = _coconut.unmatched  #70 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #70 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_0[1]  #70 (line in Coconut source)
                    if _coconut_match_kwargs:  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    j = _coconut_match_set_name_j  #70 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #70 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
                    return (func(x), j)  #70 (line in Coconut source)

            return _coconut_lambda_0  #70 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #70 (line in Coconut source)


    def __bind__(self,  #72 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #74 (line in Coconut source)
        RowParser[_coconut_typevar_B_2]]) -> RowParser[_coconut_typevar_B_2]:  #72 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #73 (line in Coconut source)
            else:  #72 (line in Coconut source)
                try: i = _coconut_lambda_locals_1['i'] if 'i' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #72 (line in Coconut source)
                except _coconut.NameError: pass  #72 (line in Coconut source)
                try: row = _coconut_lambda_locals_1['row'] if 'row' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #72 (line in Coconut source)
                except _coconut.NameError: pass  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
            else:  #72 (line in Coconut source)
                @_coconut_tco  #72 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
                    if TYPE_CHECKING:  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #72 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut.unmatched  #72 (line in Coconut source)
                        x = _coconut.unmatched  #74 (line in Coconut source)
                        j = _coconut.unmatched  #74 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #72 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #72 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_1[1]  #72 (line in Coconut source)
                    if _coconut_match_kwargs:  #72 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    j = _coconut_match_set_name_j  #72 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #72 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
                    return _coconut_tail_call_of(((asTypeOf)(func(x), self)).run)(row, j)  #74 (line in Coconut source)

            return _coconut_lambda_1  #72 (line in Coconut source)
        return RowParser(  #72 (line in Coconut source)
            lambda row, i: self.run(row, i).__bind__(  #73 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #74 (line in Coconut source)
            (lambda: (lambda: i, lambda: row, ))))))  #73 (line in Coconut source)


    def __alt__(self, other: RowParser[_coconut_typevar_B_3]) -> RowParser[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #78 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__alt__(other.run(row, i)))  #79 (line in Coconut source)


    def __repr__(self) -> str:  #81 (line in Coconut source)
        return "<RowParser>"  #81 (line in Coconut source)


    #: numFieldsRemaining :: RowParser Int

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #81 (line in Coconut source)

numFieldsRemaining: RowParser[int] = RowParser(lambda row, i: Ok((len(row) - i, i)))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


# What differs between databases:


class Dialect():  #91 (line in Coconut source)
    """
    How a database's columns are values. A row is anything with a length, and
    slices that are lists of columns.
    """  #95 (line in Coconut source)
    #: methods with which a type says how it's a column or a row itself
    from_field = "__fromField__"  #97 (line in Coconut source)
    from_row = "__fromRow__"  #98 (line in Coconut source)
    to_field = "__toField__"  #99 (line in Coconut source)
    to_row = "__toRow__"  #100 (line in Coconut source)

    #: whether a list within a row is one column, rather than all that are left
    has_arrays = False  #103 (line in Coconut source)

    #: tuples that are one column
    scalars: T.Tuple[T.Any, ...] = ()  #106 (line in Coconut source)

    def column(self, origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #108 (line in Coconut source)
        """A parser of the next column, as a type."""  #109 (line in Coconut source)
        raise NotImplementedError()  #110 (line in Coconut source)


    def is_null(self, column: T.Any) -> bool:  #112 (line in Coconut source)
        raise NotImplementedError()  #113 (line in Coconut source)


    def to_column(self, x: T.Any) -> T.Any:  #115 (line in Coconut source)
        """What a value is as a parameter."""  #116 (line in Coconut source)
        raise NotImplementedError()  #117 (line in Coconut source)


    def unknown_error(self) -> Exception:  #119 (line in Coconut source)
        """The exception for a parser that failed without saying why."""  #120 (line in Coconut source)
        raise NotImplementedError()  #121 (line in Coconut source)


    def mismatch(self, row: T.Any, slots: int) -> Exception:  #123 (line in Coconut source)
        """The exception for a row that doesn't have as many columns as its type."""  #124 (line in Coconut source)
        raise NotImplementedError()  #125 (line in Coconut source)


    # Rows as values:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def row_parser(db: Dialect, tp: T.Any, is_nested: bool=False) -> RowParser[T.Any]:  #131 (line in Coconut source)
    """
    A parser of a type from its columns; within another type, a list is only
    one column if the database has those.
    """  #135 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #137 (line in Coconut source)


    return _coconut_tail_call_of(_row_parser)(db, _coconut_where_origin_0, _coconut_where_args_0, is_nested)  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_parser)  #131 (line in Coconut source)


_LISTS = (list, _abc.Sequence, _abc.Iterable)  #140 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _row_parser(db: Dialect, origin: T.Any, args: T.Tuple[T.Any, ...], is_nested: bool) -> RowParser[T.Any]:  #143 (line in Coconut source)

        _coconut_case_origin_0 = origin  #150 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, db.from_row):  #155 (line in Coconut source)
            return method(_coconut_case_origin_0, db.from_row)(*args)  #156 (line in Coconut source)
        if _coconut.isinstance(is_nested, _coconut.bool) and is_nested is True:  #162 (line in Coconut source)
            _coconut_case_origin_1 = origin  #162 (line in Coconut source)
            if db.has_arrays and _is_list(_coconut_case_origin_1, args):  #162 (line in Coconut source)
                return db.column(_coconut_case_origin_1, args)  #163 (line in Coconut source)
        _coconut_case_origin_2 = origin  #164 (line in Coconut source)
        if _coconut_case_origin_2 in (T.Any, object):  #164 (line in Coconut source)
            return _rest(db, T.Any, tuple)  #164 (line in Coconut source)
        _coconut_case_item_0 = origin  #165 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #165 (line in Coconut source)
        _coconut_case_item_1 = args  #165 (line in Coconut source)
        if _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #165 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 0 or _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 2)  #165 (line in Coconut source)
            return _rest(  #165 (line in Coconut source)
                db, _coconut_case_args_0[0] if _coconut_case_args_0 else T.Any, tuple)  #166 (line in Coconut source)
        _coconut_case_origin_3 = origin  #168 (line in Coconut source)
        if _coconut_case_origin_3 in _LISTS:  #168 (line in Coconut source)
            return _rest(  #168 (line in Coconut source)
                db, args[0] if args else T.Any, list)  #169 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_args_1 = _coconut_sentinel  #171 (line in Coconut source)
        if _is_row(db, _coconut_case_origin_4):  #171 (line in Coconut source)
            return _sequence(  #171 (line in Coconut source)
                [row_parser(db, tp, True) for tp in _parts(_coconut_case_origin_4, _coconut_case_args_1)],  #172 (line in Coconut source)
                tuple if _coconut_case_origin_4 is tuple else (lambda xs: _coconut_case_origin_4(*xs)))  #173 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #175 (line in Coconut source)
        _coconut_case_item_2 = args  #175 (line in Coconut source)
        if _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_db_0 = _coconut_case_origin_5 = _coconut_case_tp_0 = _coconut_sentinel  #175 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #180 (line in Coconut source)
            if _coconut_case_origin_5 is Maybe and _is_row(_coconut_case_db_0, type_parts(_coconut_case_tp_0)[0]):  #180 (line in Coconut source)
                return _unless_null(_coconut_case_db_0, _width(_coconut_case_db_0, _coconut_case_tp_0), row_parser(_coconut_case_db_0, _coconut_case_tp_0, True))  #181 (line in Coconut source)
        _coconut_case_db_1 = _coconut_case_origin_6 = _coconut_case_args_2 = _coconut_sentinel  #182 (line in Coconut source)
        return _coconut_case_db_1.column(_coconut_case_origin_6, _coconut_case_args_2)  #182 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('4 db, origin, args, is_nested', {"db": 'Dialect', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "is_nested": 'bool', "return": 'RowParser[T.Any]'})  #143 (line in Coconut source)
    def _row_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #150 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                db = _coconut_match_set_name_db  #150 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #150 (line in Coconut source)
                args = _coconut_match_set_name_args  #150 (line in Coconut source)
                if (defines)(origin, db.from_row):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, db.from_row))(*args)  #156 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_0 = False  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                if _coconut_match_args[3] is True:  #157 (line in Coconut source)
                    _coconut_match_set_name_db = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #157 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                db = _coconut_match_set_name_db  #157 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #157 (line in Coconut source)
                args = _coconut_match_set_name_args  #157 (line in Coconut source)
                if db.has_arrays and _is_list(origin, args):  #162 (line in Coconut source)

                    return _coconut_tail_call_of(db.column)(origin, args)  #163 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_0 = False  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                db = _coconut_match_set_name_db  #164 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #164 (line in Coconut source)
                if origin in (T.Any, object):  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(db, T.Any, tuple)  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_0 = False  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #165 (line in Coconut source)
                    _coconut_match_set_name_db = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #165 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
            _coconut_match_temp_3 = False  #165 (line in Coconut source)
            _coconut_match_temp_4 = False  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                _coconut_match_check_0 = False  #165 (line in Coconut source)
                if not _coconut_match_check_0:  #165 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #165 (line in Coconut source)
                        _coconut_match_temp_3 = True  #165 (line in Coconut source)

                if not _coconut_match_check_0:  #165 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_2  #165 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[1] == ...):  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #165 (line in Coconut source)
                        _coconut_match_temp_4 = True  #165 (line in Coconut source)

            if _coconut_match_check_0:  #165 (line in Coconut source)
                db = _coconut_match_set_name_db  #165 (line in Coconut source)
                args = _coconut_match_set_name_args  #165 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_3 or _coconut_match_temp_4):  #165 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(db, ==tuple, (() | (_, ==...)) as args, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(  #165 (line in Coconut source)
                    db, args[0] if args else T.Any, tuple)  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                db = _coconut_match_set_name_db  #168 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #168 (line in Coconut source)
                args = _coconut_match_set_name_args  #168 (line in Coconut source)
                if origin in _LISTS:  #168 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(  #168 (line in Coconut source)
                        db, args[0] if args else T.Any, list)  #169 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_0 = False  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                db = _coconut_match_set_name_db  #171 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #171 (line in Coconut source)
                args = _coconut_match_set_name_args  #171 (line in Coconut source)
                if _is_row(db, origin):  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_sequence)(  #171 (line in Coconut source)
                        [row_parser(db, tp, True) for tp in _parts(origin, args)],  #172 (line in Coconut source)
                        tuple if origin is tuple else (lambda xs: origin(*xs)))  #173 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_0 = False  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #175 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #175 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #175 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6[0]  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                db = _coconut_match_set_name_db  #175 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #175 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #175 (line in Coconut source)
                if origin is Maybe and _is_row(db, type_parts(tp)[0]):  #180 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #175 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(db, origin, (tp,), _, if origin is Maybe and _is_row(db, type_parts(tp)[0]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                    return _coconut_tail_call_of(_unless_null)(db, _width(db, tp), row_parser(db, tp, True))  #181 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_0 = False  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("db" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                db = _coconut_match_set_name_db  #182 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #182 (line in Coconut source)
                args = _coconut_match_set_name_args  #182 (line in Coconut source)

                return _coconut_tail_call_of(db.column)(origin, args)  #182 (line in Coconut source)



        if _coconut_match_check_0 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_parser', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def _is_list(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #185 (line in Coconut source)
    return origin in _LISTS or origin is tuple and args[1:] == (...,)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #185 (line in Coconut source)


def _is_row(db: Dialect, origin: T.Any) -> bool:  #189 (line in Coconut source)
    """Whether a type has several columns, going by its fields."""  #190 (line in Coconut source)
    return origin is tuple or (  #191 (line in Coconut source)
        (hasattr)(origin, "_fields") and  #192 (line in Coconut source)
        not (defines)(origin, db.from_field) and  #193 (line in Coconut source)
        not (_is_subclass)(origin, (Just, Wrapper, *db.scalars))  #194 (line in Coconut source)
        and not _is_enumeration(origin))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #189 (line in Coconut source)


def _parts(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #199 (line in Coconut source)
    return list(args) if origin is tuple else list(field_types(origin, args).values())  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _width(db: Dialect, tp: T.Any) -> int:  #203 (line in Coconut source)
    """How many columns a type has."""  #204 (line in Coconut source)
    while True:  #203 (line in Coconut source)
        origin, args = type_parts(tp)  #205 (line in Coconut source)
        if db.has_arrays and _is_list(origin, args):  #206 (line in Coconut source)
            return 1  #207 (line in Coconut source)
        if (  #208 (line in Coconut source)
            (defines)(origin, db.from_row)  #209 (line in Coconut source)
            or origin in (list, T.Any)  #210 (line in Coconut source)
            or (origin is tuple and (not args or args[-1] is ...))):  #211 (line in Coconut source)
            raise TypeError(  #213 (line in Coconut source)
                f"no FromRow instance for Maybe[{_name_of(origin)}], whose columns can't be counted")  #214 (line in Coconut source)
        if origin is Maybe and args:  #216 (line in Coconut source)
            try:  #217 (line in Coconut source)
                _coconut_tre_check_0 = _width is _coconut_recursive_func_0  #217 (line in Coconut source)
            except _coconut.NameError:  #217 (line in Coconut source)
                _coconut_tre_check_0 = False  #217 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #217 (line in Coconut source)
                (db, tp,) = (db, args[0],)  #217 (line in Coconut source)
                continue  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                return _coconut_tail_call_of(_width)(db, args[0])  #217 (line in Coconut source)

        return sum(_coconut.map(_coconut_partial(_width, db), _parts(origin, args))) if _is_row(db, origin) else 1  #218 (line in Coconut source)
        return None  #203 (line in Coconut source)


_coconut_recursive_func_0 = _width  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #203 (line in Coconut source)


def _sequence(  #221 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #222 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], T.Any]  #223 (line in Coconut source)
    ) -> RowParser[T.Any]:  #224 (line in Coconut source)
    """Each of parsers in turn."""  #225 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #227 (line in Coconut source)
        else:  #226 (line in Coconut source)
            try: i = _coconut_lambda_locals_2['i'] if 'i' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #226 (line in Coconut source)
            except _coconut.NameError: pass  #226 (line in Coconut source)
            try: row = _coconut_lambda_locals_2['row'] if 'row' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #226 (line in Coconut source)
            except _coconut.NameError: pass  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #228 (line in Coconut source)
        else:  #226 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #226 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut.unmatched  #226 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut.unmatched  #226 (line in Coconut source)
                    xs = _coconut.unmatched  #228 (line in Coconut source)
                    j = _coconut.unmatched  #228 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, j))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #226 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, j))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #226 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_7[1]  #226 (line in Coconut source)
                if _coconut_match_kwargs:  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((xs, j))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #226 (line in Coconut source)
                j = _coconut_match_set_name_j  #226 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #226 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)
                return (make(xs), j)  #228 (line in Coconut source)

        return _coconut_lambda_2  #226 (line in Coconut source)
    return RowParser(  #226 (line in Coconut source)
        lambda row, i: (fmap)(  #227 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or  #228 (line in Coconut source)
        (lambda: (lambda: i, lambda: row, )))), _in_turn(parsers, row, i, ())))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #221 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _in_turn(  #233 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #234 (line in Coconut source)
    row: T.Any,  #235 (line in Coconut source)
    i: int,  #236 (line in Coconut source)
    done: T.Tuple[T.Any, ...]  #237 (line in Coconut source)
    ) -> Result[T.Any]:  #238 (line in Coconut source)
    while True:  #233 (line in Coconut source)
        if len(done) == len(parsers):  #239 (line in Coconut source)
            return _coconut_tail_call_of(Ok)((done, i))  #240 (line in Coconut source)
        _coconut_case_match_to_0 = parsers[len(done)].run(row, i)  #241 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #242 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #242 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #242 (line in Coconut source)
            x = _coconut.unmatched  #242 (line in Coconut source)
            j = _coconut.unmatched  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ok if TYPE_CHECKING or _coconut_type(Ok) is _coconut_type else _coconut_checkable(Ok)):  #242 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #242 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #242 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #242 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #242 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_9[1]  #242 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_0:  #242 (line in Coconut source)
            x = _coconut_match_set_name_x  #242 (line in Coconut source)
            j = _coconut_match_set_name_j  #242 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #242 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #242 (line in Coconut source)
            try:  #243 (line in Coconut source)
                _coconut_tre_check_0 = _in_turn is _coconut_recursive_func_1  #243 (line in Coconut source)
            except _coconut.NameError:  #243 (line in Coconut source)
                _coconut_tre_check_0 = False  #243 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #243 (line in Coconut source)
                (parsers, row, i, done,) = (parsers, row, j, (*done, x),)  #243 (line in Coconut source)
                continue  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                return _coconut_tail_call_of(_in_turn)(parsers, row, j, (*done, x))  #243 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #244 (line in Coconut source)
            errors = _coconut_case_match_to_0  #244 (line in Coconut source)
            return errors  #245 (line in Coconut source)
        return None  #233 (line in Coconut source)

_coconut_recursive_func_1 = _in_turn  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #233 (line in Coconut source)


def _rest(db: Dialect, tp: T.Any, make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #248 (line in Coconut source)
    """The columns that are left, all as a tp."""  #249 (line in Coconut source)
    one = db.column(*type_parts(tp))  #250 (line in Coconut source)
    return RowParser(lambda row, i: _sequence([one,] * (len(row) - i), make).run(row, i))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #248 (line in Coconut source)


def _unless_null(db: Dialect, width: int, parser: RowParser[T.Any]) -> RowParser[T.Any]:  #254 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #255 (line in Coconut source)
        else:  #255 (line in Coconut source)
            try: i = _coconut_lambda_locals_3['i'] if 'i' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #255 (line in Coconut source)
            except _coconut.NameError: pass  #255 (line in Coconut source)
            try: row = _coconut_lambda_locals_3['row'] if 'row' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #255 (line in Coconut source)
            except _coconut.NameError: pass  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #258 (line in Coconut source)
        else:  #255 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #255 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #255 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut.unmatched  #255 (line in Coconut source)
                    x = _coconut.unmatched  #258 (line in Coconut source)
                    j = _coconut.unmatched  #258 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #255 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #255 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #255 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #255 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_10[1]  #255 (line in Coconut source)
                if _coconut_match_kwargs:  #255 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, j))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)
                j = _coconut_match_set_name_j  #255 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #255 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
                return (Just(x), j)  #258 (line in Coconut source)

        return _coconut_lambda_3  #255 (line in Coconut source)
    return RowParser(lambda row, i: (  #255 (line in Coconut source)
        Ok((nothing, i + width))  #256 (line in Coconut source)
        if all(map(db.is_null, row[i:i + width])) and i + width <= len(row)  #257 (line in Coconut source)
        else (fmap)(((lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), parser.run(row, i))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #254 (line in Coconut source)


def convert_row(db: Dialect, parser: RowParser[T.Any], row: T.Any) -> T.Any:  #262 (line in Coconut source)
    """What parser makes of a whole row, or an exception."""  #263 (line in Coconut source)
    _coconut_case_match_to_1 = parser.run(row, 0)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_sentinel  #265 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #265 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #265 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #265 (line in Coconut source)
        _coconut_match_set_name_used = _coconut.unmatched  #265 (line in Coconut source)
        x = _coconut.unmatched  #265 (line in Coconut source)
        used = _coconut.unmatched  #265 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Ok if TYPE_CHECKING or _coconut_type(Ok) is _coconut_type else _coconut_checkable(Ok)):  #265 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #265 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #265 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #265 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #265 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_13[1]  #265 (line in Coconut source)
                _coconut_case_match_check_1 = True  #265 (line in Coconut source)
    if _coconut_case_match_check_1:  #265 (line in Coconut source)
        x = _coconut_match_set_name_x  #265 (line in Coconut source)
        used = _coconut_match_set_name_used  #265 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #265 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, used))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #265 (line in Coconut source)
        if used != len(row):  #266 (line in Coconut source)
            raise db.mismatch(row, used)  #267 (line in Coconut source)
        return x  #268 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #269 (line in Coconut source)
        if not TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors))  #269 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #269 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors))):  #269 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #269 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_11[0]  #269 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #269 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #269 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #269 (line in Coconut source)
            raise db.unknown_error()  #270 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #271 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #271 (line in Coconut source)
                exc = _coconut.unmatched  #271 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors))):  #271 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #271 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #271 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #271 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 1):  #271 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_16[0]  #271 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #271 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, ColumnOutOfBounds):  #271 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, ColumnOutOfBounds, 'ColumnOutOfBounds', 0)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #271 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_case_match_check_1:  #271 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #271 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #271 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([ColumnOutOfBounds() as exc])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                assert _coconut.isinstance(exc, ColumnOutOfBounds)  #271 (line in Coconut source)
            raise db.mismatch(row, exc.errorColumnIndex)  #272 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #273 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #273 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #273 (line in Coconut source)
                exc = _coconut.unmatched  #273 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors))):  #273 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #273 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #273 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #273 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 1):  #273 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_20[0]  #273 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_case_match_check_1:  #273 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #273 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #273 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([exc])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #273 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #273 (line in Coconut source)
            raise exc  #274 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #275 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut.unmatched  #275 (line in Coconut source)
                errors = _coconut.unmatched  #275 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors))):  #275 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #275 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #275 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_21[0]  #275 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_case_match_check_1:  #275 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #275 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #275 (line in Coconut source)
            raise ManyErrors(errors)  #276 (line in Coconut source)


    # Values as rows:


    if _coconut_case_match_check_1 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #264 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #264 (line in Coconut source)
                _coconut.match_already_handled()  #264 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Ok, 1)[0] or Ok):  #264 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #264 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ok)(_coconut_case_match_to_1))[0]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #264 (line in Coconut source)
                    _coconut.match_already_handled()  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #264 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #264 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert_row)  #262 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def to_row(db: Dialect, x: T.Any) -> T.List[T.Any]:  #282 (line in Coconut source)
        """The parameters that a value is."""  #282 (line in Coconut source)

        _coconut_case_x_0 = x  #285 (line in Coconut source)
        if (defines)(_coconut_case_x_0, db.to_row):  #285 (line in Coconut source)
            return list(method(_coconut_case_x_0, db.to_row)())  #285 (line in Coconut source)
        _coconut_case_x_1 = x  #286 (line in Coconut source)
        if _is_row_value(db, _coconut_case_x_1):  #286 (line in Coconut source)
            return [column for field in tuple.__iter__(_coconut_case_x_1) for column in _columns(db, field)]  #287 (line in Coconut source)
        if _coconut.isinstance(x, list):  #291 (line in Coconut source)
            _coconut_case_x_2 = x  #291 (line in Coconut source)
            return ((list)((map)(db.to_column, _coconut_case_x_2)))  #291 (line in Coconut source)
        return noInstance("ToRow", x)  #294 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 db, x', {"db": 'Dialect', "x": 'T.Any', "return": 'T.List[T.Any]'})  #282 (line in Coconut source)
    def to_row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """The parameters that a value is."""  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #285 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_22  #285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                db = _coconut_match_set_name_db  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)
                if (defines)(x, db.to_row):  #285 (line in Coconut source)

                    return list(method(x, db.to_row)())  #285 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    _coconut_match_check_1 = False  #285 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #286 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_24  #286 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                db = _coconut_match_set_name_db  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)
                if _is_row_value(db, x):  #286 (line in Coconut source)

                    return [column for field in tuple.__iter__(x) for column in _columns(db, field)]  #287 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_1 = False  #286 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("db" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("db")  #289 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                _coconut_match_set_name_db = _coconut_match_temp_26  #289 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_27, list):  #289 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #289 (line in Coconut source)
                    if not _coconut_match_kwargs:  #289 (line in Coconut source)
                        _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                db = _coconut_match_set_name_db  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)

                return ((list)((map)(db.to_column, x)))  #291 (line in Coconut source)

        if not _coconut_match_check_1:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #294 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                x = _coconut_match_set_name_x  #294 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToRow", x)  #294 (line in Coconut source)



        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def to_row', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #297 (line in Coconut source)
def _columns(db: Dialect, x: T.Any) -> T.List[T.Any]:  #297 (line in Coconut source)
    if (defines)(x, db.to_row) or _is_field_row(db, x):  #298 (line in Coconut source)
        return _coconut_tail_call_of(to_row)(db, x)  #298 (line in Coconut source)
    return [db.to_column(x),]  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #297 (line in Coconut source)


def _is_field_row(db: Dialect, x: T.Any) -> bool:  #302 (line in Coconut source)
    return (_is_row_value(db, x)  #303 (line in Coconut source)
        and not (isinstance)(x, Wrapper)  #304 (line in Coconut source)
        and getattr(x, "_fields", None) != ())  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_field_row)  #302 (line in Coconut source)


def _is_row_value(db: Dialect, x: T.Any) -> bool:  #309 (line in Coconut source)
    """Whether x is a tuple or data type that isn't itself one column."""  #310 (line in Coconut source)
    return ((_coconut.isinstance)(  #311 (line in Coconut source)
        x, tuple) and not (isinstance)(  #312 (line in Coconut source)
        x, (Just, Nothing, *db.scalars)) and  #313 (line in Coconut source)
        not (defines)(x, db.to_field))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row_value)  #309 (line in Coconut source)


__all__ = [  #318 (line in Coconut source)
    "ColumnOutOfBounds",  #319 (line in Coconut source)
    "RowParser",  #320 (line in Coconut source)
    "numFieldsRemaining",  #321 (line in Coconut source)
    "Dialect",  #322 (line in Coconut source)
    "row_parser",  #323 (line in Coconut source)
    "convert_row",  #324 (line in Coconut source)
    "to_row"]  #325 (line in Coconut source)
