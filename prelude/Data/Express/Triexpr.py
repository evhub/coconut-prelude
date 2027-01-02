#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd372e3d0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Express/Triexpr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Triexpr: many patterns, with something for each, among which
those that match an expression are found at once.

Import it qualified: import prelude.Data.Express.Triexpr as Triexpr.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.Data.Express.Core import App  #10 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #10 (line in Coconut source)
from prelude.Data.Express.Match import Bindings  #11 (line in Coconut source)
from prelude.Data.Express.Match import matching  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Triexpr(_coconut.typing.Tuple['T.Mapping[Expr, T.Any]', '_coconut.typing.Optional[Triexpr[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('values', 'apps')  #14 (line in Coconut source)
        def __new__(cls,  #14 (line in Coconut source)
            values: 'T.Mapping[Expr, T.Any]',  #15 (line in Coconut source)
            apps: '_coconut.typing.Optional[Triexpr[T.Any]]') -> 'Triexpr[_coconut.typing.Any]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def values(self) -> 'T.Mapping[Expr, T.Any]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def apps(self) -> '_coconut.typing.Optional[Triexpr[T.Any]]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Triexpr(_coconut.NamedTuple("Triexpr", [("values", 'T.Mapping[Expr, T.Any]'), ("apps", '_coconut.typing.Optional[Triexpr[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Triexpr(_coconut_data_fields_Triexpr[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    Triexpr :: * -> *
    -- what's at each constant and variable, and for an application, a
    --  Triexpr of its function, with Triexprs of its argument
    """  #22 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('values', 'apps')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        values: T.Mapping[Expr, T.Any]  #14 (line in Coconut source)
        apps: _coconut.typing.Optional[Triexpr[T.Any]]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, apps,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    def __new__(cls,  #14 (line in Coconut source)
        values: T.Mapping[Expr, T.Any]=_coconut_frozendict(),  #15 (line in Coconut source)
        apps: _coconut.typing.Optional[Triexpr[T.Any]]=None) -> 'Triexpr[_coconut.typing.Any]':  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (values, apps))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #14 (line in Coconut source)
        _field_defaults = {"values": __new__.__defaults__[0], "apps": __new__.__defaults__[1]}  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'apps'))  #14 (line in Coconut source)

empty: Triexpr[T.Any] = Triexpr()  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


def _insert(e: Expr, update: _coconut.typing.Callable[[T.Any], T.Any], t: Triexpr[T.Any]) -> Triexpr[T.Any]:  #28 (line in Coconut source)
    return (T.cast(T.Any, t)._replace(  #29 (line in Coconut source)
            apps=_insert(  #30 (line in Coconut source)
                e.func, lambda inner: _insert(e.arg, update, (empty if inner is None else inner)), ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := t.apps) else empty if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else empty if (__coconut_none_coalesce_0__ := t.apps) is None else __coconut_none_coalesce_0__))) if  #31 (line in Coconut source)
        (isinstance)(e, App)  #33 (line in Coconut source)
        else T.cast(T.Any, t)._replace(  #34 (line in Coconut source)
            values=_coconut_frozendict({**t.values, e: update(t.values.get(e))})))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #28 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def insert(e: Expr, x: _coconut_typevar_A_1, t: Triexpr[_coconut_typevar_A_1]) -> Triexpr[_coconut_typevar_A_1]:  #40 (line in Coconut source)
    """
    insert :: Expr -> a -> Triexpr a -> Triexpr a
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(_insert)(e, lambda found: [*(([] if found is None else found)), (e, x)], t)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #40 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def unit(e: Expr, x: _coconut_typevar_A_2) -> Triexpr[_coconut_typevar_A_2]:  #47 (line in Coconut source)
    """
    unit :: Expr -> a -> Triexpr a
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(insert)(e, x, empty)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unit)  #47 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #54 (line in Coconut source)

def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[Expr, _coconut_typevar_A_3])]) -> Triexpr[_coconut_typevar_A_3]:  #54 (line in Coconut source)
    """
    fromList :: [(Expr, a)] -> Triexpr a
    """  #57 (line in Coconut source)
    return reduce(lambda t, pair: insert(*pair, t), pairs, empty)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #54 (line in Coconut source)


def _leaves(t: Triexpr[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #61 (line in Coconut source)
    """What's kept for each expression."""  #62 (line in Coconut source)
    return [  #63 (line in Coconut source)
        *t.values.values(),  #64 (line in Coconut source)
        *(x for inner in _leaves(t.apps) for x in _leaves(inner))  #65 (line in Coconut source)
        ] if t.apps is not None else [*t.values.values(),]  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #61 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #69 (line in Coconut source)

def toList(t: Triexpr[_coconut_typevar_A_4]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Expr, _coconut_typevar_A_4])]:  #69 (line in Coconut source)
    """
    toList :: Triexpr a -> [(Expr, a)]
    """  #72 (line in Coconut source)
    return [pair for found in _leaves(t) for pair in found]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #69 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #76 (line in Coconut source)

def merge(s: Triexpr[_coconut_typevar_A_5], t: Triexpr[_coconut_typevar_B_0]) -> Triexpr[_coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_0]]:  #76 (line in Coconut source)
    """
    merge :: Triexpr a -> Triexpr a -> Triexpr a
    """  #79 (line in Coconut source)
    return reduce(lambda so_far, pair: insert(*pair, so_far), toList(t), T.cast(T.Any, s))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #76 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_1], t: Triexpr[_coconut_typevar_A_6]) -> Triexpr[_coconut_typevar_B_1]:  #83 (line in Coconut source)
    """
    map :: (a -> b) -> Triexpr a -> Triexpr b
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((e, func(x)) for e, x in toList(t)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #83 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #90 (line in Coconut source)

def lookup(e: Expr, t: Triexpr[_coconut_typevar_A_7]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Expr, Bindings, _coconut_typevar_A_7])]:  #90 (line in Coconut source)
    """
    lookup :: Expr -> Triexpr a -> [(Expr, [(Expr,Expr)], a)]
    -- the patterns that an expression matches, what their variables stand for
    --  then, and what's kept for them
    """  #95 (line in Coconut source)
    return [  #96 (line in Coconut source)
        (pattern, known, x)  #97 (line in Coconut source)
        for known, found in _look(e, t, {})  #98 (line in Coconut source)
        for pattern, x in found]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #90 (line in Coconut source)


def _look(e: Expr, t: Triexpr[T.Any], known: Bindings) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Bindings, T.Any])]:  #103 (line in Coconut source)
    return [*((found, x)  #105 (line in Coconut source)
            for pattern, x in t.values.items()  #106 (line in Coconut source)
            if (found := matching(e, pattern, known)) is not None), *(  #107 (line in Coconut source)
            result  #110 (line in Coconut source)
            for so_far, inner in (  #111 (line in Coconut source)
                _look(e.func, t.apps, known) if (isinstance)(e, App) and t.apps is not None  #112 (line in Coconut source)
                else [])  #113 (line in Coconut source)
            for result in _look(e.arg, inner, so_far))]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look)  #103 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "empty",  #121 (line in Coconut source)
    "fromList",  #122 (line in Coconut source)
    "insert",  #123 (line in Coconut source)
    "lookup",  #124 (line in Coconut source)
    "map",  #125 (line in Coconut source)
    "merge",  #126 (line in Coconut source)
    "toList",  #127 (line in Coconut source)
    "Triexpr",  #128 (line in Coconut source)
    "unit"]  #129 (line in Coconut source)
