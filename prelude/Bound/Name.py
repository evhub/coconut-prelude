#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4113b273

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Bound/Name.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Bound.Name (the bound package): bound variables that remember what they were
called, for messages, without that making any difference to ==.
"""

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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Bound.Scope import abstract  #10 (line in Coconut source)
from prelude.Bound.Scope import abstractEither  #10 (line in Coconut source)
from prelude.Bound.Scope import instantiate  #10 (line in Coconut source)
from prelude.Bound.Scope import instantiate1  #10 (line in Coconut source)
from prelude.Bound.Scope import instantiateEither  #10 (line in Coconut source)
from prelude.Bound.Scope import Scope  #10 (line in Coconut source)
from prelude.Control.Comonad import extract  #18 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #20 (line in Coconut source)
from prelude.Data.Bifunctor import first  #21 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Name(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_N_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_B_0]):  #24 (line in Coconut source)
        __match_args__ = ('name', 'value')  #24 (line in Coconut source)
        def __new__(cls, name: '_coconut_typevar_N_0', value: '_coconut_typevar_B_0'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def name(self) -> '_coconut_typevar_N_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def value(self) -> '_coconut_typevar_B_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Name(_coconut.NamedTuple("Name", [("name", '_coconut_typevar_N_0'), ("value", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_B_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Name(_coconut_data_fields_Name[_coconut_typevar_N_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_B_0]):  #24 (line in Coconut source)
    """
    data Name n b = Name n b
    """  #27 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('name', 'value')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        name: _coconut_typevar_N_0  #24 (line in Coconut source)
        value: _coconut_typevar_B_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #29 (line in Coconut source)
        return ((isinstance)(other, Name) and self.value == other.value)  #30 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #33 (line in Coconut source)
        return not self == other  #33 (line in Coconut source)


    def __hash__(self) -> int:  #35 (line in Coconut source)
        return hash(self.value)  #35 (line in Coconut source)


    def __lt__(self, other) -> bool:  #37 (line in Coconut source)
        return self.value < other.value  #37 (line in Coconut source)


    def __le__(self, other) -> bool:  #39 (line in Coconut source)
        return self.value <= other.value  #39 (line in Coconut source)


    def __gt__(self, other) -> bool:  #41 (line in Coconut source)
        return self.value > other.value  #41 (line in Coconut source)


    def __ge__(self, other) -> bool:  #43 (line in Coconut source)
        return self.value >= other.value  #43 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Name[_coconut_typevar_N_0, _coconut_typevar_C_0]:  #45 (line in Coconut source)
        return Name(self.name, func(self.value))  #45 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #47 (line in Coconut source)
        return [self.value,]  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(  #49 (line in Coconut source)
            Name, self.name), func(self.value))  #50 (line in Coconut source)


    def __bimap__(self, on_name: T.Any, on_value: T.Any) -> T.Any:  #53 (line in Coconut source)
        return Name(  #53 (line in Coconut source)
            on_name(self.name), on_value(self.value))  #54 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_B_0:  #57 (line in Coconut source)
        return self.value  #57 (line in Coconut source)


    def __duplicate__(self) -> Name[_coconut_typevar_N_0, Name[_coconut_typevar_N_0, _coconut_typevar_B_0]]:  #59 (line in Coconut source)
        return Name(self.name, self)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #59 (line in Coconut source)

_Name: Iso = iso(lambda n: (n.name, n.value), lambda pair: Name(*pair))  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #65 (line in Coconut source)

def name(x: Name[_coconut_typevar_N_1, T.Any]) -> _coconut_typevar_N_1:  #65 (line in Coconut source)
    """
    name :: Name n b -> n
    """  #68 (line in Coconut source)
    return x.name  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def abstractName(  #72 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #73 (line in Coconut source)
    term: T.Any  #74 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #75 (line in Coconut source)
    """
    abstractName :: Monad f => (a -> Maybe b) -> f a -> Scope (Name a b) f a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(abstract)((lambda a: fmap(_coconut_partial(Name, a), func(a))), term)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstractName)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def abstract1Name(a: T.Any, term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #82 (line in Coconut source)
    """
    abstract1Name :: (Monad f, Eq a) => a -> f a -> Scope (Name a ()) f a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(abstractName)(lambda x: Just(()) if x == a else nothing, term)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstract1Name)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def abstractEitherName(  #89 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #90 (line in Coconut source)
    term: T.Any  #91 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #92 (line in Coconut source)
    """
    abstractEitherName :: Monad f => (a -> Either b c) -> f a -> Scope (Name a b) f c
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(abstractEither)(lambda a: first(_coconut_partial(Name, a), func(a)), term)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstractEitherName)  #89 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def instantiateName(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #99 (line in Coconut source)
    """
    instantiateName :: (Monad f, Comonad n) => (b -> f a) -> Scope (n b) f a -> f a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(instantiate)(_coconut_base_compose(extract, (func, 0, False)), scope)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateName)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def instantiate1Name(term: T.Any, scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #106 (line in Coconut source)
    """
    instantiate1Name :: Monad f => f a -> Scope n f a -> f a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(instantiate1)(term, scope)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiate1Name)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def instantiateEitherName(  #113 (line in Coconut source)
    func: _coconut.typing.Callable[[Either[T.Any, T.Any]], T.Any],  #114 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #115 (line in Coconut source)
    ) -> T.Any:  #116 (line in Coconut source)
    """
    instantiateEitherName :: (Monad f, Comonad n) => (Either b a -> f c) -> Scope (n b) f a -> f c
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(instantiateEither)(_coconut_base_compose(_coconut_partial(first, extract), (func, 0, False)), scope)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateEitherName)  #113 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "Name",  #124 (line in Coconut source)
    "_Name",  #125 (line in Coconut source)
    "name",  #126 (line in Coconut source)
    "abstractName",  #127 (line in Coconut source)
    "abstract1Name",  #128 (line in Coconut source)
    "abstractEitherName",  #129 (line in Coconut source)
    "instantiateName",  #130 (line in Coconut source)
    "instantiate1Name",  #131 (line in Coconut source)
    "instantiateEitherName"]  #132 (line in Coconut source)
