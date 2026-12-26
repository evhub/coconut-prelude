#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e7d93b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for declaring instances (instance) and type classes (overloaded)."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from collections import deque  #4 (line in Coconut source)
from collections import Counter  #4 (line in Coconut source)
from decimal import Decimal  #5 (line in Coconut source)

from prelude import Maybe  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import instance  #7 (line in Coconut source)
from prelude import overloaded  #7 (line in Coconut source)
from prelude import noInstance  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import join  #7 (line in Coconut source)
from prelude import ap  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import mconcat  #7 (line in Coconut source)
from prelude import foldMap  #7 (line in Coconut source)
from prelude import traverse  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import minBound  #7 (line in Coconut source)
from prelude import alt  #7 (line in Coconut source)
from prelude import empty  #7 (line in Coconut source)
from prelude import toList  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #29 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #29 (line in Coconut source)
from prelude.base.do_notation import do  #30 (line in Coconut source)
from prelude.base.do_notation import among  #30 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #31 (line in Coconut source)
from prelude.Data.Monoid import Sum  #32 (line in Coconut source)
from prelude.Data.Aeson import encode  #33 (line in Coconut source)
from prelude.Data.Aeson import String  #33 (line in Coconut source)
from prelude.tests.helpers import raised  #34 (line in Coconut source)


class Money():  #37 (line in Coconut source)
    """A type from some other library: neither a tuple nor an iterable, and with no Haskell methods."""  #38 (line in Coconut source)

    def __init__(self, cents: int) -> None:  #40 (line in Coconut source)
        self.cents = cents  # NOQA (initialization)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #41 (line in Coconut source)

@instance(Money)  #44 (line in Coconut source)
class MoneyInstances(Money):  #45 (line in Coconut source)
    @staticmethod  #46 (line in Coconut source)
    def __mempty__() -> Money:  #47 (line in Coconut source)
        return Money(0)  #47 (line in Coconut source)


    def __mappend__(self, other: Money) -> Money:  #49 (line in Coconut source)
        return Money(self.cents + other.cents)  #49 (line in Coconut source)


    def __show__(self) -> str:  #51 (line in Coconut source)
        return f"${self.cents / 100:.2f}"  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __minBound__() -> Money:  #54 (line in Coconut source)
        return Money(0)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #56 (line in Coconut source)
        return _coconut_tail_call_of(String)(show(self))  #56 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #56 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

def test_instance_for_a_class() -> None:  #59 (line in Coconut source)
    assert show((_coconut_op_U3c_U3e)(Money(150), Money(275))) == "$4.25"  #60 (line in Coconut source)
    assert show(mconcat([Money(1), Money(2), Money(3)])) == "$0.06"  #61 (line in Coconut source)
    assert show(mappend(Money(5), mempty)) == "$0.05"  #62 (line in Coconut source)
    assert show(foldMap(Money, [100, 200])) == "$3.00"  #63 (line in Coconut source)
    assert show(Just([Money(1),])) == "Just [$0.01]"  #64 (line in Coconut source)
    assert minBound(Money).cents == 0  #65 (line in Coconut source)
    assert encode([Money(1),]) == b'["$0.01"]'  #66 (line in Coconut source)
    assert not (hasattr)(Money(1), "__show__")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_for_a_class)  #59 (line in Coconut source)


class Premium(Money):  #70 (line in Coconut source)
    """Instances apply to subclasses, unless they have methods of their own."""  #71 (line in Coconut source)

    def __show__(self) -> str:  #73 (line in Coconut source)
        return "a premium of " + str(self.cents)  #73 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #73 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

class Fee(Money):  #76 (line in Coconut source)
    pass  #77 (line in Coconut source)


def test_instance_inheritance() -> None:  #80 (line in Coconut source)
    assert show(Premium(3)) == "a premium of 3"  #81 (line in Coconut source)
    assert show(Fee(3)) == "$0.03"  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_inheritance)  #80 (line in Coconut source)


class Box(_coconut.collections.namedtuple("Box", ('value',))):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('value',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)



@instance(Box)  #88 (line in Coconut source)
class BoxMonad(Box):  #89 (line in Coconut source)
    @staticmethod  #90 (line in Coconut source)
    def __pure__(x: T.Any) -> Box:  #91 (line in Coconut source)
        return Box(x)  #91 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Box:  #93 (line in Coconut source)
        return Box(func(self.value))  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __bind__(self, func: T.Any) -> Box:  #95 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.value)  #95 (line in Coconut source)


    def __bimap__(self, f: T.Any, g: T.Any) -> Box:  #97 (line in Coconut source)
        return Box((f(self.value), g(self.value)))  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #97 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)

def test_functor_and_monad_instances() -> None:  #100 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Box(1)) == Box(2)  #101 (line in Coconut source)
    assert (bind)(Box(1), (lambda x: pure(x + 1))) == Box(2)  #102 (line in Coconut source)
    assert join(Box(Box(3))) == Box(3)  #103 (line in Coconut source)
    assert (ap)(Box((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Box(1)) == Box(2)  #104 (line in Coconut source)
    assert bimap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), Box(5)) == Box((6, 10))  #105 (line in Coconut source)

    @do  #107 (line in Coconut source)
    async def added() -> T.Any:  #108 (line in Coconut source)
        x = await among(Box(1))  # type: ignore  #109 (line in Coconut source)
        y = await among(Box(2))  # type: ignore  #110 (line in Coconut source)
        return pure(x + y)  #111 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"T": lambda: T})  #107 (line in Coconut source)


    assert added() == Box(3)  #113 (line in Coconut source)


# an instance for a type written in C, which can't have attributes set on it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functor_and_monad_instances)  #100 (line in Coconut source)


@instance(Decimal)  #117 (line in Coconut source)
class DecimalInstances(Decimal):  #118 (line in Coconut source)
    @staticmethod  #119 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def __mempty__() -> Decimal:  #120 (line in Coconut source)
        return _coconut_tail_call_of(Decimal)(0)  #120 (line in Coconut source)


    def __mappend__(self, other: Decimal) -> Decimal:  #122 (line in Coconut source)
        return self + other  #122 (line in Coconut source)


    def __show__(self) -> str:  #124 (line in Coconut source)
        return str(self)  #124 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #124 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

@instance(Counter)  #127 (line in Coconut source)
class CounterMonoid(Counter):  #128 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #129 (line in Coconut source)
        return self + other  #129 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #129 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)

def test_instances_for_builtin_types() -> None:  #132 (line in Coconut source)
    assert mconcat([Decimal("1.5"), Decimal("2.25")]) == Decimal("3.75")  #133 (line in Coconut source)
    assert show(Just(Decimal("1.5"))) == "Just 1.5"  #134 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Counter("aab"), Counter("ab")) == Counter("aaabb")  #135 (line in Coconut source)
    # the default instances still apply to everything else
    assert (_coconut_op_U3c_U3e)(deque([1,]), deque([2,])) == deque([1, 2])  #137 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({"a": 1}, {"a": 2}) == {"a": 1}  #138 (line in Coconut source)


# Type classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances_for_builtin_types)  #132 (line in Coconut source)


@overloaded  #144 (line in Coconut source)
def describe(x: T.Any, loudly: bool=False) -> str:  #145 (line in Coconut source)
    """describe has a default implementation."""  #146 (line in Coconut source)
    return f"a {type(x).__name__}" + ("!" if loudly else "")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #144 (line in Coconut source)


@overloaded  #150 (line in Coconut source)
@_coconut_tco  #151 (line in Coconut source)
def area(shape: T.Any) -> float:  #151 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Shape", shape)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #150 (line in Coconut source)


@overloaded  #154 (line in Coconut source)
@_coconut_tco  #155 (line in Coconut source)
def example(tp: type) -> T.Any:  #155 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Example", tp)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(example)  #154 (line in Coconut source)


class Square(_coconut.NamedTuple("Square", [("side", 'float')])):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('side',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        side: float  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)

    def __area__(self) -> float:  #159 (line in Coconut source)
        return self.side**2  #159 (line in Coconut source)


    def __describe__(self, loudly: bool=False) -> str:  #161 (line in Coconut source)
        return f"a square of side {self.side}"  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    def __example__() -> Square:  #165 (line in Coconut source)
        return Square(1)  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #165 (line in Coconut source)

@instance(int, float)  #168 (line in Coconut source)
class NumberInstances():  #169 (line in Coconut source)
    def __describe__(self: T.Any, loudly: bool=False) -> str:  #170 (line in Coconut source)
        return f"the number {self}" + (  #170 (line in Coconut source)
            "!!" if loudly else "")  #171 (line in Coconut source)


    @staticmethod  #174 (line in Coconut source)
    def __example__() -> int:  #175 (line in Coconut source)
        return 42  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #175 (line in Coconut source)

@instance(list)  #178 (line in Coconut source)
class ListInstances(list):  #179 (line in Coconut source)
    def __describe__(self, loudly: bool=False) -> str:  #180 (line in Coconut source)
        return "a list of " + ", ".join(  #180 (line in Coconut source)
            (describe(x, loudly=loudly) for x in self))  #181 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #180 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #180 (line in Coconut source)

@instance(Maybe)  #185 (line in Coconut source)
class MaybeInstances():  #186 (line in Coconut source)
    def __describe__(self: T.Any, loudly: bool=False) -> str:  #187 (line in Coconut source)
        _coconut_case_match_to_0 = self  #188 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #189 (line in Coconut source)
            x = _coconut_sentinel  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #189 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #189 (line in Coconut source)
                _coconut_case_match_check_0 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_0:  #189 (line in Coconut source)
            x = _coconut_match_set_name_x  #189 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
            return "just " + describe(x)  #189 (line in Coconut source)
        return "nothing"  #190 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #190 (line in Coconut source)

def test_overloaded() -> None:  #193 (line in Coconut source)
    assert describe("s") == "a str"  #194 (line in Coconut source)
    assert describe("s", loudly=True) == "a str!"  #195 (line in Coconut source)
    assert describe(3, True) == "the number 3!!"  #196 (line in Coconut source)
    assert describe([1, "s", 2.5]) == "a list of the number 1, a str, the number 2.5"  #197 (line in Coconut source)
    assert describe(Just(1)) == "just the number 1"  #198 (line in Coconut source)
    assert describe(nothing) == "nothing"  #199 (line in Coconut source)
    assert describe(Square(2)) == "a square of side 2"  #200 (line in Coconut source)
    assert describe.__doc__ == "describe has a default implementation.", TYPE_CHECKING or _coconut_assert_msg('describe.__doc__ == "describe has a default implementation."', 'describe.__doc__', describe.__doc__)  #201 (line in Coconut source)
    assert area(Square(3)) == 9  #202 (line in Coconut source)
    assert str(raised(lambda: area("s"))) == "no Shape instance for <class 'str'>"  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overloaded)  #193 (line in Coconut source)


def test_overloaded_on_types() -> None:  #206 (line in Coconut source)
    assert example(int) == 42  #207 (line in Coconut source)
    assert example(Square) == Square(1)  #208 (line in Coconut source)
    # an instance's ordinary methods apply to its values, not to the type itself
    assert describe(int) == "a type"  #210 (line in Coconut source)
    assert str(raised(lambda: example(str))) == "no Example instance for <class 'str'>"  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overloaded_on_types)  #206 (line in Coconut source)


def test_instance_errors() -> None:  #214 (line in Coconut source)
    assert (isinstance)(raised(lambda: instance()), TypeError)  #215 (line in Coconut source)
    assert (  #216 (line in Coconut source)
        str(raised(lambda: instance("Money")))  #217 (line in Coconut source)
        == "instance takes the types to declare instances for, not 'Money'")  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_errors)  #214 (line in Coconut source)


def test_default_instances_unaffected() -> None:  #222 (line in Coconut source)
    assert toList([1,]) == [1,]  #223 (line in Coconut source)
    assert traverse(lambda x: Just(x), [1, 2]) == Just([1, 2])  #224 (line in Coconut source)
    assert alt(nothing, empty) == nothing  #225 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Sum(1), Sum(2)) == Sum(3)  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_default_instances_unaffected)  #222 (line in Coconut source)
