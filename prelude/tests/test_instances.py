#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x128b94f2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for declaring instances (instance) and type classes (overloaded)."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
from prelude.base.instances import defines  #31 (line in Coconut source)
from prelude.base.instances import method  #31 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #32 (line in Coconut source)
from prelude.Data.Monoid import Sum  #33 (line in Coconut source)
from prelude.Data.Aeson import encode  #34 (line in Coconut source)
from prelude.Data.Aeson import String  #34 (line in Coconut source)
from prelude.tests.helpers import raised  #35 (line in Coconut source)


class Money():  #38 (line in Coconut source)
    """A type from some other library: neither a tuple nor an iterable, and with no Haskell methods."""  #39 (line in Coconut source)

    def __init__(self, cents: int) -> None:  #41 (line in Coconut source)
        self.cents = cents  # NOQA (initialization)  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #42 (line in Coconut source)

@instance(Money)  #45 (line in Coconut source)
class MoneyInstances(Money):  #46 (line in Coconut source)
    @staticmethod  #47 (line in Coconut source)
    def __mempty__() -> Money:  #48 (line in Coconut source)
        return Money(0)  #48 (line in Coconut source)


    def __mappend__(self, other: Money) -> Money:  #50 (line in Coconut source)
        return Money(self.cents + other.cents)  #50 (line in Coconut source)


    def __show__(self) -> str:  #52 (line in Coconut source)
        return f"${self.cents / 100:.2f}"  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __minBound__() -> Money:  #55 (line in Coconut source)
        return Money(0)  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(String)(show(self))  #57 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #57 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

def test_instance_for_a_class() -> None:  #60 (line in Coconut source)
    assert show((_coconut_op_U3c_U3e)(Money(150), Money(275))) == "$4.25"  #61 (line in Coconut source)
    assert show(mconcat([Money(1), Money(2), Money(3)])) == "$0.06"  #62 (line in Coconut source)
    assert show(mappend(Money(5), mempty)) == "$0.05"  #63 (line in Coconut source)
    assert show(foldMap(Money, [100, 200])) == "$3.00"  #64 (line in Coconut source)
    assert show(Just([Money(1),])) == "Just [$0.01]"  #65 (line in Coconut source)
    assert minBound(Money).cents == 0  #66 (line in Coconut source)
    assert encode([Money(1),]) == b'["$0.01"]'  #67 (line in Coconut source)
    assert not (hasattr)(Money(1), "__show__")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_for_a_class)  #60 (line in Coconut source)


class Premium(Money):  #71 (line in Coconut source)
    """Instances apply to subclasses, unless they have methods of their own."""  #72 (line in Coconut source)

    def __show__(self) -> str:  #74 (line in Coconut source)
        return "a premium of " + str(self.cents)  #74 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #74 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)

class Fee(Money):  #77 (line in Coconut source)
    pass  #78 (line in Coconut source)


def test_instance_inheritance() -> None:  #81 (line in Coconut source)
    assert show(Premium(3)) == "a premium of 3"  #82 (line in Coconut source)
    assert show(Fee(3)) == "$0.03"  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_inheritance)  #81 (line in Coconut source)


class Box(_coconut.collections.namedtuple("Box", ('value',))):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('value',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)



@instance(Box)  #89 (line in Coconut source)
class BoxMonad(Box):  #90 (line in Coconut source)
    @staticmethod  #91 (line in Coconut source)
    def __pure__(x: T.Any) -> Box:  #92 (line in Coconut source)
        return Box(x)  #92 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Box:  #94 (line in Coconut source)
        return Box(func(self.value))  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __bind__(self, func: T.Any) -> Box:  #96 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.value)  #96 (line in Coconut source)


    def __bimap__(self, f: T.Any, g: T.Any) -> Box:  #98 (line in Coconut source)
        return Box((f(self.value), g(self.value)))  #98 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

def test_functor_and_monad_instances() -> None:  #101 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Box(1)) == Box(2)  #102 (line in Coconut source)
    assert (bind)(Box(1), (lambda x: pure(x + 1))) == Box(2)  #103 (line in Coconut source)
    assert join(Box(Box(3))) == Box(3)  #104 (line in Coconut source)
    assert (ap)(Box((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Box(1)) == Box(2)  #105 (line in Coconut source)
    assert bimap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), Box(5)) == Box((6, 10))  #106 (line in Coconut source)

    @do  #108 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #109 (line in Coconut source)
    async def added() -> T.Any:  #109 (line in Coconut source)
        x = await among(Box(1))  # type: ignore  #110 (line in Coconut source)
        y = await among(Box(2))  # type: ignore  #111 (line in Coconut source)
        return pure(x + y)  #112 (line in Coconut source)


    assert added() == Box(3)  #114 (line in Coconut source)


# an instance for a type written in C, which can't have attributes set on it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functor_and_monad_instances)  #101 (line in Coconut source)


@instance(Decimal)  #118 (line in Coconut source)
class DecimalInstances(Decimal):  #119 (line in Coconut source)
    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __mempty__() -> Decimal:  #121 (line in Coconut source)
        return _coconut_tail_call_of(Decimal)(0)  #121 (line in Coconut source)


    def __mappend__(self, other: Decimal) -> Decimal:  #123 (line in Coconut source)
        return self + other  #123 (line in Coconut source)


    def __show__(self) -> str:  #125 (line in Coconut source)
        return str(self)  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

@instance(Counter)  #128 (line in Coconut source)
class CounterMonoid(Counter):  #129 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #130 (line in Coconut source)
        return self + other  #130 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #130 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #130 (line in Coconut source)

def test_instances_for_builtin_types() -> None:  #133 (line in Coconut source)
    assert mconcat([Decimal("1.5"), Decimal("2.25")]) == Decimal("3.75")  #134 (line in Coconut source)
    assert show(Just(Decimal("1.5"))) == "Just 1.5"  #135 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Counter("aab"), Counter("ab")) == Counter("aaabb")  #136 (line in Coconut source)
    # the default instances still apply to everything else
    assert (_coconut_op_U3c_U3e)(deque([1,]), deque([2,])) == deque([1, 2])  #138 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({"a": 1}, {"a": 2}) == {"a": 1}  #139 (line in Coconut source)


# Type classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances_for_builtin_types)  #133 (line in Coconut source)


@overloaded  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
def describe(x: T.Any, loudly: bool=False) -> str:  #146 (line in Coconut source)
    """describe has a default implementation."""  #147 (line in Coconut source)
    return f"a {type(x).__name__}" + ("!" if loudly else "")  #148 (line in Coconut source)



@overloaded  #151 (line in Coconut source)
@_coconut_tco  #152 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
def area(shape: T.Any) -> float:  #152 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Shape", shape)  #152 (line in Coconut source)



@overloaded  #155 (line in Coconut source)
@_coconut_tco  #156 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
def example(tp: type) -> T.Any:  #156 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Example", tp)  #156 (line in Coconut source)



class Square(_coconut.NamedTuple("Square", [("side", 'float')])):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('side',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        side: float  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

    def __area__(self) -> float:  #160 (line in Coconut source)
        return self.side**2  #160 (line in Coconut source)


    def __describe__(self, loudly: bool=False) -> str:  #162 (line in Coconut source)
        return f"a square of side {self.side}"  #163 (line in Coconut source)


    @staticmethod  #165 (line in Coconut source)
    def __example__() -> Square:  #166 (line in Coconut source)
        return Square(1)  #166 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #166 (line in Coconut source)

@instance(int, float)  #169 (line in Coconut source)
class NumberInstances():  #170 (line in Coconut source)
    def __describe__(self: T.Any, loudly: bool=False) -> str:  #171 (line in Coconut source)
        return f"the number {self}" + (  #171 (line in Coconut source)
            "!!" if loudly else "")  #172 (line in Coconut source)


    @staticmethod  #175 (line in Coconut source)
    def __example__() -> int:  #176 (line in Coconut source)
        return 42  #176 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #176 (line in Coconut source)

@instance(list)  #179 (line in Coconut source)
class ListInstances(list):  #180 (line in Coconut source)
    def __describe__(self, loudly: bool=False) -> str:  #181 (line in Coconut source)
        return "a list of " + ", ".join(  #181 (line in Coconut source)
            [describe(x, loudly=loudly) for x in self])  #182 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #181 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)

@instance(Maybe)  #186 (line in Coconut source)
class MaybeInstances():  #187 (line in Coconut source)
    def __describe__(self: T.Any, loudly: bool=False) -> str:  #188 (line in Coconut source)
        _coconut_case_match_to_0 = self  #189 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #190 (line in Coconut source)
            x = _coconut.unmatched  #190 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #190 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #190 (line in Coconut source)
                _coconut_case_match_check_0 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_0:  #190 (line in Coconut source)
            x = _coconut_match_set_name_x  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
            return "just " + describe(x)  #190 (line in Coconut source)
        return "nothing"  #191 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #191 (line in Coconut source)

def test_overloaded() -> None:  #194 (line in Coconut source)
    assert describe("s") == "a str"  #195 (line in Coconut source)
    assert describe("s", loudly=True) == "a str!"  #196 (line in Coconut source)
    assert describe(3, True) == "the number 3!!"  #197 (line in Coconut source)
    assert describe([1, "s", 2.5]) == "a list of the number 1, a str, the number 2.5"  #198 (line in Coconut source)
    assert describe(Just(1)) == "just the number 1"  #199 (line in Coconut source)
    assert describe(nothing) == "nothing"  #200 (line in Coconut source)
    assert describe(Square(2)) == "a square of side 2"  #201 (line in Coconut source)
    assert describe.__doc__ == "describe has a default implementation.", TYPE_CHECKING or _coconut_assert_msg('describe.__doc__ == "describe has a default implementation."', 'describe.__doc__', describe.__doc__)  #202 (line in Coconut source)
    assert area(Square(3)) == 9  #203 (line in Coconut source)
    assert str(raised(lambda: area("s"))) == "no Shape instance for <class 'str'>"  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overloaded)  #194 (line in Coconut source)


def test_overloaded_on_types() -> None:  #207 (line in Coconut source)
    assert example(int) == 42  #208 (line in Coconut source)
    assert example(Square) == Square(1)  #209 (line in Coconut source)
    # an instance's ordinary methods apply to its values, not to the type itself
    assert describe(int) == "a type"  #211 (line in Coconut source)
    assert str(raised(lambda: example(str))) == "no Example instance for <class 'str'>"  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overloaded_on_types)  #207 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #215 (line in Coconut source)
if TYPE_CHECKING:  #215 (line in Coconut source)
    class _coconut_data_fields_Labelled(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #215 (line in Coconut source)
        __match_args__ = ('value',)  #215 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #215 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #215 (line in Coconut source)
        @_coconut.property  #215 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    class _coconut_data_fields_Labelled(_coconut.NamedTuple("Labelled", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #215 (line in Coconut source)
        __slots__ = ()  #215 (line in Coconut source)
class Labelled(_coconut_data_fields_Labelled[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('value',)  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        value: _coconut_typevar_A_0  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)

    @staticmethod  #216 (line in Coconut source)
    def __label__() -> str:  #217 (line in Coconut source)
        return "labelled"  #217 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #217 (line in Coconut source)

@instance(list)  #220 (line in Coconut source)
class _LabelledList(list):  #221 (line in Coconut source)
    @staticmethod  #222 (line in Coconut source)
    def __label__() -> str:  #223 (line in Coconut source)
        return "list"  #223 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #223 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

def test_types_with_arguments() -> None:  #226 (line in Coconut source)
    types = [Labelled, Labelled[int], list, T.List[int], int, T.Union[int, str], T.Any]  #227 (line in Coconut source)
    assert [(defines)(tp, "__label__") for tp in types] == [True,] * 4 + [False,] * 3  #228 (line in Coconut source)
    assert [method(tp, "__label__")() for tp in types[:4]] == [  #229 (line in Coconut source)
        "labelled", "labelled", "list", "list"]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_with_arguments)  #226 (line in Coconut source)


def test_instance_errors() -> None:  #234 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: instance()), TypeError)  #235 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        str(raised(lambda: instance("Money")))  #237 (line in Coconut source)
        == "instance takes the types to declare instances for, not 'Money'")  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instance_errors)  #234 (line in Coconut source)


def test_default_instances_unaffected() -> None:  #242 (line in Coconut source)
    assert toList([1,]) == [1,]  #243 (line in Coconut source)
    assert traverse(lambda x: Just(x), [1, 2]) == Just([1, 2])  #244 (line in Coconut source)
    assert alt(nothing, empty) == nothing  #245 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Sum(1), Sum(2)) == Sum(3)  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_default_instances_unaffected)  #242 (line in Coconut source)
