#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae0c61fe

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/Ord.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ord: orderings, comparing, Down, and clamp.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.base.types import Ord  #8 (line in Coconut source)
from prelude.base.types import Ordering  #8 (line in Coconut source)
from prelude.base.types import LT  #8 (line in Coconut source)
from prelude.base.types import EQ  #8 (line in Coconut source)
from prelude.base.types import GT  #8 (line in Coconut source)
from prelude.base.types import lt  #8 (line in Coconut source)
from prelude.base.types import eq  #8 (line in Coconut source)
from prelude.base.types import gt  #8 (line in Coconut source)
from prelude.base.types import compare  #8 (line in Coconut source)
from prelude.base.types import max  #8 (line in Coconut source)
from prelude.base.types import min  #8 (line in Coconut source)
from prelude.base.newtype import Wrapper  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", bound='Ord', infer_variance=True)  #24 (line in Coconut source)
    @_coconut.typing.overload  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def comparing(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]:  #24 (line in Coconut source)
        """
    comparing :: Ord a => (b -> a) -> b -> b -> Ordering
    -- e.g. sortBy(comparing(fst) <> comparing(snd), xs)
    """  #24 (line in Coconut source)

        return lambda x, y: compare(func(x), func(y))  #31 (line in Coconut source)
    @_coconut.typing.overload  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def comparing(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #24 (line in Coconut source)
        """
    comparing :: Ord a => (b -> a) -> b -> b -> Ordering
    -- e.g. sortBy(comparing(fst) <> comparing(snd), xs)
    """  #24 (line in Coconut source)

        return compare(func(x), func(y))  #32 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def comparing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    comparing :: Ord a => (b -> a) -> b -> b -> Ordering
    -- e.g. sortBy(comparing(fst) <> comparing(snd), xs)
    """  #24 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    @_coconut_match_params(('0 func', '0 func, x, y'))  #24 (line in Coconut source)
    def comparing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    comparing :: Ord a => (b -> a) -> b -> b -> Ordering
    -- e.g. sortBy(comparing(fst) <> comparing(snd), xs)
    """  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                func = _coconut_match_set_name_func  #31 (line in Coconut source)

                return lambda x, y: compare(func(x), func(y))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #32 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #32 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #32 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                func = _coconut_match_set_name_func  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
                y = _coconut_match_set_name_y  #32 (line in Coconut source)

                return _coconut_tail_call_of(compare)(func(x), func(y))  #32 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def comparing[A, B <: Ord]', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Down(_coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __match_args__ = ('getDown',)  #37 (line in Coconut source)
        def __new__(cls, getDown: '_coconut_typevar_A_1'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def getDown(self) -> '_coconut_typevar_A_1':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Down(_coconut.NamedTuple("Down", [("getDown", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
@deriving(Read)  #35 (line in Coconut source)
@derive_data_methods  #36 (line in Coconut source)
class Down(_coconut_data_fields_Down[_coconut_typevar_A_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
    """
    newtype Down a = Down {getDown :: a}
    -- reverses the ordering of the wrapped value; e.g. sortOn(Down, xs)
    --  sorts xs in descending order
    """  #42 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('getDown',)  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        getDown: _coconut_typevar_A_1  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDown,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #37 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #37 (line in Coconut source)
        __iter_getitem__ = None  #37 (line in Coconut source)
    __record_syntax__ = False  #43 (line in Coconut source)

    def __lt__(self, other: Down[T.Any]) -> bool:  # type: ignore  #45 (line in Coconut source)
        return other.getDown < self.getDown  # type: ignore  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Down[_coconut_typevar_B_1]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Down)(func(self.getDown))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def __pure__(x: T.Any) -> Down[T.Any]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Down)(x)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Down[_coconut_typevar_B_2]]) -> Down[_coconut_typevar_B_2]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.getDown)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __mappend__(self, other: Down[_coconut_typevar_B_3]) -> Down[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #54 (line in Coconut source)
        from prelude.base.classes import mappend  #55 (line in Coconut source)
        return _coconut_tail_call_of(Down)(mappend(self.getDown, other.getDown))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __mempty__() -> Down[T.Any]:  #59 (line in Coconut source)
        from prelude.base.classes import mempty  #60 (line in Coconut source)
        return _coconut_tail_call_of(Down)(mempty)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getDown',))  #61 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def clamp(bounds: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2]), x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #64 (line in Coconut source)
    """
    clamp :: Ord a => (a, a) -> a -> a
    """  #67 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #69 (line in Coconut source)


    return _coconut_tail_call_of(min)(_coconut_where_hi_0, max(_coconut_where_lo_0, x))  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #64 (line in Coconut source)


getDown = ((lambda _coconut_obj: _coconut_obj.getDown) if TYPE_CHECKING else _coconut.operator.attrgetter("getDown"))  #72 (line in Coconut source)


__all__ = [  #75 (line in Coconut source)
    "Ord",  #76 (line in Coconut source)
    "Ordering",  #77 (line in Coconut source)
    "LT",  #78 (line in Coconut source)
    "EQ",  #79 (line in Coconut source)
    "GT",  #80 (line in Coconut source)
    "lt",  #81 (line in Coconut source)
    "eq",  #82 (line in Coconut source)
    "gt",  #83 (line in Coconut source)
    "compare",  #84 (line in Coconut source)
    "max",  #85 (line in Coconut source)
    "min",  #86 (line in Coconut source)
    "comparing",  #87 (line in Coconut source)
    "Down",  #88 (line in Coconut source)
    "clamp",  #89 (line in Coconut source)
    "getDown"]  #90 (line in Coconut source)
