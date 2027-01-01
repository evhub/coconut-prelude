#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda9c1380

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/Falsify/ShrinkTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.ShrinkTree: a value and what it shrinks to, as Hedgehog has them.

    from prelude.Test.Falsify.ShrinkTree import ShrinkTree
    import prelude.Test.Falsify.ShrinkTree as ShrinkTree
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.show import show  #10 (line in Coconut source)


def _no_shrinks() -> _coconut.typing.Iterable[ShrinkTree[T.Any]]:  #13 (line in Coconut source)
    return ()  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_shrinks)  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_ShrinkTree(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('value', 'shrinks')  #16 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', shrinks: '_coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def shrinks(self) -> '_coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_ShrinkTree(_coconut.NamedTuple("ShrinkTree", [("value", '_coconut_typevar_A_0'), ("shrinks", '_coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class ShrinkTree(_coconut_data_fields_ShrinkTree[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    newtype ShrinkTree a = WrapShrinkTree {unwrapShrinkTree :: Tree a}
    -- shrinks() gives the trees of the smaller values, best first
    """  #20 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('value', 'shrinks')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        value: _coconut_typevar_A_0  #16 (line in Coconut source)
        shrinks: _coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, shrinks,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls, value: _coconut_typevar_A_0, shrinks: _coconut.typing.Callable[[], _coconut.typing.Iterable[ShrinkTree[_coconut_typevar_A_0]]]=_no_shrinks):  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (value, shrinks))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #16 (line in Coconut source)
        _field_defaults = {"shrinks": __new__.__defaults__[0]}  #16 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> ShrinkTree[_coconut_typevar_B_0]:  #22 (line in Coconut source)
        return ShrinkTree(  #22 (line in Coconut source)
            func(self.value), lambda: map(_coconut.operator.methodcaller("__fmap__", func), self.shrinks()))  #23 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #26 (line in Coconut source)
        return ((_coconut.isinstance)(other, ShrinkTree)  #27 (line in Coconut source)
            and self.value == other.value  #28 (line in Coconut source)
            and list(self.shrinks()) == list(other.shrinks()))  #29 (line in Coconut source)


    def __hash__(self) -> int:  #32 (line in Coconut source)
        return hash(self.value)  #32 (line in Coconut source)


    def __show__(self) -> str:  #34 (line in Coconut source)
        return "\n".join(_drawn(self)) + "\n"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'shrinks'))  #34 (line in Coconut source)

def _drawn(tree: ShrinkTree[T.Any]) -> T.List[str]:  #37 (line in Coconut source)
    """The lines of a picture of a tree."""  #38 (line in Coconut source)
    _coconut_where_subtrees_0 = list(tree.shrinks())  #47 (line in Coconut source)


    return [  #39 (line in Coconut source)
        *show(tree.value).split("\n"), *(  #40 (line in Coconut source)
            line  #42 (line in Coconut source)
            for i, sub in enumerate(_coconut_where_subtrees_0, start=1)  #43 (line in Coconut source)
            for line in _branch(_drawn(sub), i == len(_coconut_where_subtrees_0)))]  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #37 (line in Coconut source)


def _branch(lines: T.List[str], is_last: bool) -> T.List[str]:  #50 (line in Coconut source)
    return [  #51 (line in Coconut source)
        "|",  #52 (line in Coconut source)
        ("`- " if is_last else "+- ") + lines[0],  #53 (line in Coconut source)
        *(("   " if is_last else "|  ") + line for line in lines[1:])]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_branch)  #50 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)

def unfold(x: _coconut_typevar_A_1, shrinker: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Iterable[_coconut_typevar_A_1]]) -> ShrinkTree[_coconut_typevar_A_1]:  #58 (line in Coconut source)
    """
    unfold :: a -> (a -> [a]) -> ShrinkTree a
    -- from a function that shrinks, as QuickCheck has them
    """  #62 (line in Coconut source)
    return ShrinkTree(x, lambda: map(_coconut_complex_partial(unfold, {1: shrinker}, 2, ()), shrinker(x)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #58 (line in Coconut source)


__all__ = [  #66 (line in Coconut source)
    "ShrinkTree",  #67 (line in Coconut source)
    "unfold"]  #68 (line in Coconut source)
