#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x604c2360

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Function.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Function: falsify's generators of functions, which can be
shown, and which shrink to one that gives something else for only a few
arguments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import collections.abc as _abc  #8 (line in Coconut source)
import math as _math  #9 (line in Coconut source)
from fractions import Fraction as _Fraction  #10 (line in Coconut source)

from prelude.base.classes import liftA2  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.enum import maxBound  #14 (line in Coconut source)
from prelude.base.enum import minBound  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import ConcreteFun  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Later  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Map  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Nil  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Prod  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Sum  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Table  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import Unit  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import apply  #17 (line in Coconut source)
from prelude.Data.Falsify.ConcreteFun import render  #17 (line in Coconut source)
from prelude.Data.Int import FixedInt  #20 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import AtRoot  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Below  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Later as _Later  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import NoShrinks  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Shrinks  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Draw  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Pure  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import delay  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import evaluate  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import lazily  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import firstThen  #34 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import shrinkToNothing  #34 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import NotShrunk  #35 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import Node  #35 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import SampleTree  #35 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import Shrunk  #35 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import view  #35 (line in Coconut source)
from prelude.typevars import TypeForm  #36 (line in Coconut source)
from prelude.util import _union_variants  #37 (line in Coconut source)
from prelude.util import field_types  #37 (line in Coconut source)
from prelude.util import type_parts  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Fun(_coconut.typing.Tuple['ConcreteFun[_coconut_typevar_A_0, _coconut_typevar_B_0]', '_coconut_typevar_B_0', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #40 (line in Coconut source)
        __match_args__ = ('concrete', 'defaultValue', 'isFullyShrunk')  #40 (line in Coconut source)
        def __new__(cls, concrete: 'ConcreteFun[_coconut_typevar_A_0, _coconut_typevar_B_0]', defaultValue: '_coconut_typevar_B_0', isFullyShrunk: 'bool'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def concrete(self) -> 'ConcreteFun[_coconut_typevar_A_0, _coconut_typevar_B_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def defaultValue(self) -> '_coconut_typevar_B_0':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def isFullyShrunk(self) -> 'bool':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Fun(_coconut.NamedTuple("Fun", [("concrete", 'ConcreteFun[_coconut_typevar_A_0, _coconut_typevar_B_0]'), ("defaultValue", '_coconut_typevar_B_0'), ("isFullyShrunk", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Fun(_coconut_data_fields_Fun[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #40 (line in Coconut source)
    """
    data Fun a b
    -- a generated function, which can be called. A Fun from a pair (or a
    --  tuple of more) can also be called with its parts. It's shown as <fun>
    --  until it can't shrink any more, since it can be infinite before that.
    """  #46 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('concrete', 'defaultValue', 'isFullyShrunk')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        concrete: ConcreteFun[_coconut_typevar_A_0, _coconut_typevar_B_0]  #40 (line in Coconut source)
        defaultValue: _coconut_typevar_B_0  #40 (line in Coconut source)
        isFullyShrunk: bool  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (concrete, defaultValue, isFullyShrunk,) = _coconut.data_field_getters(3)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    @_coconut_tco  #48 (line in Coconut source)
    def __call__(self, *args: T.Any) -> _coconut_typevar_B_0:  #48 (line in Coconut source)
        return _coconut_tail_call_of(apply)(  #48 (line in Coconut source)
            self.concrete,  #49 (line in Coconut source)
            self.defaultValue,  #50 (line in Coconut source)
            args[0] if len(args) == 1 else T.cast(T.Any, args))  #51 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Fun[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #54 (line in Coconut source)
        return Fun(  #54 (line in Coconut source)
            self.concrete.__fmap__(func), func(self.defaultValue), self.isFullyShrunk)  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __show__(self) -> str:  #58 (line in Coconut source)
        if self.isFullyShrunk:  #59 (line in Coconut source)
            return _coconut_tail_call_of(render)(self.concrete, self.defaultValue)  #59 (line in Coconut source)
        return "<fun>"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('concrete', 'defaultValue', 'isFullyShrunk'))  #58 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def applyFun(f: Fun[_coconut_typevar_A_1, _coconut_typevar_B_1], x: _coconut_typevar_A_1) -> _coconut_typevar_B_1:  #63 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #63 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def applyFun2(f: Fun[T.Any, _coconut_typevar_C_1], x: T.Any, y: T.Any) -> _coconut_typevar_C_1:  #70 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> (a -> b -> c)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(f)(x, y)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #70 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def applyFun3(f: Fun[T.Any, _coconut_typevar_D_0], x: T.Any, y: T.Any, z: T.Any) -> _coconut_typevar_D_0:  #77 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> (a -> b -> c -> d)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(f)(x, y, z)  #81 (line in Coconut source)


# Functions of each kind of type. Each is made from a generator of results, and
# only works out the parts of itself that are needed.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #77 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    _Maker = _coconut.TypeAliasType("_Maker", '_coconut.typing.Callable[[Gen[T.Any]], Gen[ConcreteFun[T.Any, T.Any]]]')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _Maker = _coconut_type_alias('_Maker', '_coconut.typing.Callable[[Gen[T.Any]], Gen[ConcreteFun[T.Any, T.Any]]]', _coconut.globals())  #88 (line in Coconut source)



@_coconut_tco  #91 (line in Coconut source)
def _later(gen: Gen[T.Any]) -> Gen[T.Any]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(lazily(gen).__fmap__)(Later)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _or_nil(gen: Gen[T.Any]) -> Gen[T.Any]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(shrinkToNothing(gen).__fmap__)(lambda f: maybe(Nil(), ident, f))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_nil)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _table(lo: int, hi: int, gen: Gen[T.Any]) -> Gen[T.Any]:  #98 (line in Coconut source)
    """
    A function of the numbers from lo to hi, as a binary search tree, of which
    each node can shrink to nothing, and so can its value. There are a lot of
    nodes, so this does at once what _later, _or_nil, and liftA2 would.
    """  #103 (line in Coconut source)
    if lo > hi:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(Nil())  #104 (line in Coconut source)
    return _coconut_tail_call_of(_Draw)(_coconut_partial(_lazy_node, lo, hi, gen))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #98 (line in Coconut source)


def _lazy_node(  #107 (line in Coconut source)
    lo: int,  #108 (line in Coconut source)
    hi: int,  #109 (line in Coconut source)
    gen: Gen[T.Any],  #110 (line in Coconut source)
    tree: SampleTree) -> (  #111 (line in Coconut source)
    _coconut.typing.Tuple[ConcreteFun[T.Any, T.Any], Shrinks]):  #112 (line in Coconut source)
    _coconut_where_result_0 = memoize()(lambda: _node(lo, hi, gen, tree))  #114 (line in Coconut source)


    return (Later(lambda: _coconut_where_result_0()[0]), _Later(lambda: _coconut_where_result_0()[1]))  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lazy_node)  #107 (line in Coconut source)


def _node(  #117 (line in Coconut source)
    lo: int,  #118 (line in Coconut source)
    hi: int,  #119 (line in Coconut source)
    gen: Gen[T.Any],  #120 (line in Coconut source)
    tree: SampleTree) -> (  #121 (line in Coconut source)
    _coconut.typing.Tuple[ConcreteFun[T.Any, T.Any], Shrinks]):  #122 (line in Coconut source)
    if lo > hi:  #123 (line in Coconut source)
        return (Nil(), NoShrinks())  #124 (line in Coconut source)
    mid = (lo + hi) // 2  #125 (line in Coconut source)
    is_there, inside, tree_shrinks = _optionally(tree)  #126 (line in Coconut source)
    if not is_there:  #127 (line in Coconut source)
        return (Nil(), NoShrinks())  #128 (line in Coconut source)
    s, for_value, below = view(inside)  #129 (line in Coconut source)
    has_value, value_tree, value_shrinks = _optionally(for_value)  #130 (line in Coconut source)
    value, shrinks = evaluate(gen, value_tree) if has_value else (None, NoShrinks())  #131 (line in Coconut source)
    t, for_smaller, for_larger = view(below)  #132 (line in Coconut source)
    smaller, smaller_shrinks = _lazy_node(lo, mid - 1, gen, for_smaller)  #133 (line in Coconut source)
    larger, larger_shrinks = _lazy_node(mid + 1, hi, gen, for_larger)  #134 (line in Coconut source)
    return (  #135 (line in Coconut source)
        Table(mid, Just(value) if has_value else nothing, smaller, larger),  #136 (line in Coconut source)
        tree_shrinks(Below(  #137 (line in Coconut source)
            s,  #138 (line in Coconut source)
            for_value,  #139 (line in Coconut source)
            below,  #140 (line in Coconut source)
            value_shrinks(shrinks),  #141 (line in Coconut source)
            Below(t, for_smaller, for_larger, smaller_shrinks, larger_shrinks, False),  #142 (line in Coconut source)
            False)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #117 (line in Coconut source)


def _optionally(tree: SampleTree) -> (_coconut.typing.Tuple[bool, SampleTree, _coconut.typing.Callable[[Shrinks], Shrinks]]):  #148 (line in Coconut source)
    """
    Whether something that can shrink to nothing is there, the tree for it, and
    what can be smaller given what can be in that tree.
    """  #152 (line in Coconut source)
    _coconut_where_s_0, _coconut_where_flag_0, _coconut_where_rest_0 = view(tree)  #167 (line in Coconut source)
    _coconut_where_sample_0, _coconut_where_l_0, _coconut_where_r_0 = view(_coconut_where_flag_0)  #168 (line in Coconut source)


    return (  #153 (line in Coconut source)
        (isinstance)(_coconut_where_sample_0, NotShrunk),  #154 (line in Coconut source)
        _coconut_where_rest_0, _coconut_complex_partial(Below, {0: _coconut_where_s_0, 1: _coconut_where_flag_0, 2: _coconut_where_rest_0, 3:  #156 (line in Coconut source)
            AtRoot(  #160 (line in Coconut source)
                lambda: (Node(Shrunk(0), _coconut_where_l_0, _coconut_where_r_0),)) if  #161 (line in Coconut source)
            (isinstance)(_coconut_where_sample_0, NotShrunk) else NoShrinks(), 5: False}, 6, ()))  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optionally)  #148 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _unit(gen: Gen[T.Any]) -> Gen[T.Any]:  #171 (line in Coconut source)
    return _coconut_tail_call_of(_or_nil)(gen.__fmap__(Unit))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _sum(left: _Maker, right: _Maker, gen: Gen[T.Any]) -> Gen[T.Any]:  #174 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #174 (line in Coconut source)
        Sum, _later(_or_nil(left(gen))), _later(_or_nil(right(gen))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum)  #174 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _prod(first: _Maker, second: _Maker, gen: Gen[T.Any]) -> Gen[T.Any]:  #179 (line in Coconut source)
    return _coconut_tail_call_of(first(_later(delay(lambda: second(gen)))).__fmap__)(Prod)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prod)  #179 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _map(  #183 (line in Coconut source)
    to: _coconut.typing.Callable[[T.Any], T.Any],  #184 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #185 (line in Coconut source)
    maker: _Maker,  #186 (line in Coconut source)
    gen: Gen[T.Any]  #187 (line in Coconut source)
    ) -> Gen[T.Any]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(maker(gen).__fmap__)(_coconut_partial(Map, to, back))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _none(_: Gen[T.Any]) -> Gen[T.Any]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(Nil())  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_none)  #191 (line in Coconut source)


def _sums(makers: _coconut.typing.Sequence[_Maker]) -> _Maker:  #194 (line in Coconut source)
    """A function of any of several types, by nested Eithers."""  #195 (line in Coconut source)
    return (  #196 (line in Coconut source)
        _none if not makers  #197 (line in Coconut source)
        else makers[0] if len(makers) == 1  #198 (line in Coconut source)
        else _coconut_partial(_sum, makers[0], _sums(makers[1:])))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sums)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _injected(i: int, n: int, x: T.Any) -> T.Any:  #203 (line in Coconut source)
    """A value of the type at i among n, as an argument of what _sums makes."""  #204 (line in Coconut source)
    if n == 1:  #205 (line in Coconut source)
        return x  #205 (line in Coconut source)
    if i == 0:  #205 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #205 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_injected(i - 1, n - 1, x))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_injected)  #203 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _chosen(n: int, x: T.Any, i: int=0) -> (_coconut.typing.Tuple[int, T.Any]):  #208 (line in Coconut source)
    """Which type a value is of, and the value."""  #209 (line in Coconut source)
    while True:  #208 (line in Coconut source)
        _coconut_case_match_to_0 = x  #209 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #211 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #211 (line in Coconut source)
            y = _coconut.unmatched  #211 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #211 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #211 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[0]  #211 (line in Coconut source)
                _coconut_case_match_check_0 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_0:  #211 (line in Coconut source)
            y = _coconut_match_set_name_y  #211 (line in Coconut source)
        if _coconut_case_match_check_0 and not (i < n - 1):  #211 (line in Coconut source)
            _coconut_case_match_check_0 = False  #211 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                assert i < n - 1  #211 (line in Coconut source)
            return (i, y)  #212 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #213 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #213 (line in Coconut source)
                y = _coconut.unmatched  #213 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #213 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #213 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #213 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_case_match_check_0:  #213 (line in Coconut source)
                y = _coconut_match_set_name_y  #213 (line in Coconut source)
            if _coconut_case_match_check_0 and not (i < n - 1):  #213 (line in Coconut source)
                _coconut_case_match_check_0 = False  #213 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    assert i < n - 1  #213 (line in Coconut source)
                try:  #214 (line in Coconut source)
                    _coconut_tre_check_0 = _chosen is _coconut_recursive_func_0  #214 (line in Coconut source)
                except _coconut.NameError:  #214 (line in Coconut source)
                    _coconut_tre_check_0 = False  #214 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #214 (line in Coconut source)
                    (n, x, i,) = (n, y, i + 1,)  #214 (line in Coconut source)
                    continue  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    return _coconut_tail_call_of(_chosen)(n, y, i + 1)  #214 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                y = _coconut_sentinel  #215 (line in Coconut source)
            return (i, x)  #216 (line in Coconut source)
        return None  #208 (line in Coconut source)

_coconut_recursive_func_0 = _chosen  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #208 (line in Coconut source)


def _prods(makers: _coconut.typing.Sequence[_Maker]) -> _Maker:  #219 (line in Coconut source)
    """A function of a tuple, by nested pairs."""  #220 (line in Coconut source)
    return (  #221 (line in Coconut source)
        _unit if not makers  #222 (line in Coconut source)
        else makers[0] if len(makers) == 1  #223 (line in Coconut source)
        else _coconut_partial(_prod, makers[0], _prods(makers[1:])))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prods)  #219 (line in Coconut source)


if TYPE_CHECKING:  #228 (line in Coconut source)
    def _nested(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #228 (line in Coconut source)
        """A tuple as an argument of what _prods makes."""  #228 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #231 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #231 (line in Coconut source)
            return ()  #231 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #232 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 1:  #232 (line in Coconut source)
            _coconut_case_x_0 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #232 (line in Coconut source)
            return _coconut_case_x_0  #232 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #233 (line in Coconut source)
        _coconut_case_item_0 = xs  #233 (line in Coconut source)
        if _coconut.bool():  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #233 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #233 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #233 (line in Coconut source)
            return (_coconut_case_x_1, _nested(rest))  #233 (line in Coconut source)


        raise _coconut.NotImplementedError  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #228 (line in Coconut source)
    def _nested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """A tuple as an argument of what _prods makes."""  #228 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not _coconut_match_check_0:  #231 (line in Coconut source)
            if not TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #231 (line in Coconut source)
                if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #231 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
                if _coconut_match_check_0:  #231 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #231 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)

                    return ()  #231 (line in Coconut source)

        if not _coconut_match_check_0:  #232 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #232 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                if _coconut_match_check_0:  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  #232 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #232 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)

                    return x  #232 (line in Coconut source)

        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #233 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #233 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_4) >= 1:  #233 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #233 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[1:]  #233 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #233 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #233 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                return (x, _nested(rest))  #233 (line in Coconut source)



        if _coconut_match_check_0 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nested', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




def _flat(n: int, x: T.Any) -> T.Tuple[T.Any, ...]:  #236 (line in Coconut source)
    return () if n == 0 else (x,) if n == 1 else (x[0],) + _flat(n - 1, x[1])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #236 (line in Coconut source)


def _tuple_of(makers: _coconut.typing.Sequence[_Maker], make: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> _Maker:  #240 (line in Coconut source)
    return _coconut_partial(_map,  #241 (line in Coconut source)
        _coconut_base_compose(_builtin_tuple, (_nested, 0, False)),  #242 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(_flat, len(makers)), (make, 0, False)),  #243 (line in Coconut source)
        _prods(makers))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_of)  #240 (line in Coconut source)


def _builtin_tuple(x: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #248 (line in Coconut source)
    return tuple(  #248 (line in Coconut source)
        tuple.__iter__(x) if (_coconut.isinstance)(x, tuple) else x)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_builtin_tuple)  #248 (line in Coconut source)


def _list_of(maker: _Maker) -> _Maker:  #253 (line in Coconut source)
    """A function of a list, of which each element is a function of the rest."""  #254 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([x, *xs]) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #257 (line in Coconut source)
    else:  #255 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #255 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #255 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #255 (line in Coconut source)
                x = _coconut.unmatched  #257 (line in Coconut source)
                xs = _coconut.unmatched  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #255 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #255 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_6[1]  #255 (line in Coconut source)
            if _coconut_match_kwargs:  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
            x = _coconut_match_set_name_x  #255 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #255 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #255 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
            return [x, *xs]  #257 (line in Coconut source)

    return _coconut_lambda_partial(_map,  #255 (line in Coconut source)
        lambda xs: Right((xs[0], xs[1:])) if xs else Left(()),  #256 (line in Coconut source)
        _either_of(lambda _: [], (((lambda _coconut_lambda_arg_0: ([([x, *xs]) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))),  #257 (line in Coconut source)
        _coconut_lambda_partial(_sum, _unit, _coconut_lambda_partial(_prod, maker, lambda gen: _list_of(maker)(gen))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #253 (line in Coconut source)


def _either_of(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #262 (line in Coconut source)
    return lambda x: f(x.x) if (isinstance)(x, Left) else g(x.x)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #262 (line in Coconut source)


_bytes: _Maker = _list_of(_coconut_partial(_table, 0, 255))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _integral(gen: Gen[T.Any]) -> Gen[T.Any]:  #269 (line in Coconut source)
    """A function of an integer, by its bytes (the lowest first) and whether it's negative."""  #270 (line in Coconut source)
    return _coconut_tail_call_of(_map)(_to_bytes, _from_bytes, _coconut_partial(_sum, _bytes, _bytes), gen)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral)  #269 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _to_bytes(n: int) -> Either[T.List[int], T.List[int]]:  #274 (line in Coconut source)
    _coconut_where_size_0 = n if n >= 0 else -1 - n  #278 (line in Coconut source)


    return _coconut_tail_call_of((Left if n >= 0 else Right))(  #275 (line in Coconut source)
        list(_coconut_where_size_0.to_bytes((_coconut_where_size_0.bit_length() + 7) // 8, "little")))  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_bytes)  #274 (line in Coconut source)


def _from_bytes(x: T.Any) -> int:  #281 (line in Coconut source)
    _coconut_where_n_0 = int.from_bytes(bytes(x.x), "little")  #283 (line in Coconut source)


    return _coconut_where_n_0 if (isinstance)(x, Left) else -1 - _coconut_where_n_0  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_bytes)  #281 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _float_ratio(x: float) -> (_coconut.typing.Tuple[int, int]):  #286 (line in Coconut source)
    if _math.isfinite(x):  #287 (line in Coconut source)
        return _coconut_tail_call_of(x.as_integer_ratio)()  #287 (line in Coconut source)
    return (0 if x != x else 1 if x > 0 else -1, 0)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_ratio)  #286 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _from_ratio(ratio: (_coconut.typing.Tuple[int, int])) -> float:  #292 (line in Coconut source)
    _coconut_where_n_1, _coconut_where_d_0 = ratio  #294 (line in Coconut source)


    if _coconut_where_d_0 != 0:  #293 (line in Coconut source)
        return _coconut_where_n_1 / _coconut_where_d_0  #293 (line in Coconut source)
    if _coconut_where_n_1 == 0:  #293 (line in Coconut source)
        return _math.nan  #293 (line in Coconut source)
    return _coconut_tail_call_of(_math.copysign)(_math.inf, _coconut_where_n_1)  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_ratio)  #292 (line in Coconut source)


_pair_of_ints: _Maker = _coconut_partial(_prod, _integral, _integral)  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def function(tp: T.Any, gen: Gen[_coconut_typevar_B_2]) -> Gen[ConcreteFun[T.Any, _coconut_typevar_B_2]]:  #300 (line in Coconut source)
    """
    function :: Function a => Gen b -> Gen (a :-> b)
    -- for an argument of a type: a number, str, bool, None, a list, tuple,
    --  dict, frozenset, or union of such types, a data type with annotated
    --  fields, or a type with a __function__ static method, which gets gen
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_maker_for(tp))(gen)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(function)  #300 (line in Coconut source)


def _maker_for(tp: T.Any) -> _Maker:  #310 (line in Coconut source)
    """How to make functions of a type, whose parts are only looked at when they're needed."""  #311 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #313 (line in Coconut source)


    return lambda gen: delay(lambda: _maker(_coconut_where_origin_0, _coconut_where_args_0, tp)(gen))  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maker_for)  #310 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _maker(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> _Maker:  #316 (line in Coconut source)
        """The _Maker for a type, given its origin and arguments."""  #316 (line in Coconut source)

        _coconut_case_origin_0 = origin  #319 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__function__"):  #319 (line in Coconut source)
            return (lambda gen: method(_coconut_case_origin_0, "__function__")(*args, gen))  #320 (line in Coconut source)
        _coconut_case_item_1 = origin  #322 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            return _coconut_lambda_partial(_map,  #322 (line in Coconut source)
                lambda x: Right(()) if x else Left(()), (_coconut_complex_partial(isinstance, {1: Right}, 2, ())), _coconut_partial(_sum, _unit, _unit))  #323 (line in Coconut source)
        _coconut_case_item_2 = origin  #325 (line in Coconut source)
        if _coconut.bool():  #325 (line in Coconut source)
            return _coconut_lambda_partial(_map,  #325 (line in Coconut source)
                lambda s: [ord(c) for c in s], lambda cs: "".join(_coconut.map(chr, cs)), _list_of(_integral))  #326 (line in Coconut source)
        _coconut_case_item_3 = origin  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            return _coconut_partial(_map, list, bytes, _bytes)  #328 (line in Coconut source)
        _coconut_case_item_4 = origin  #329 (line in Coconut source)
        if _coconut.bool():  #329 (line in Coconut source)
            return _coconut_partial(_map, _float_ratio, _from_ratio, _pair_of_ints)  #329 (line in Coconut source)
        _coconut_case_item_5 = origin  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            return _coconut_lambda_partial(_map,  #330 (line in Coconut source)
                lambda x: (x.numerator, x.denominator), lambda x: _Fraction(*x), _pair_of_ints)  #331 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #333 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #333 (line in Coconut source)
            return _integral  #333 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #334 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_2, type) and issubclass(_coconut_case_origin_2, FixedInt):  #334 (line in Coconut source)
            return (_coconut_partial(_map, int, _coconut_case_origin_2, _integral if _coconut_case_origin_2._bits > 8 else _coconut_partial(_table,  #335 (line in Coconut source)
                    int(minBound(_coconut_case_origin_2)), int(maxBound(_coconut_case_origin_2)))))  #336 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #339 (line in Coconut source)
        _coconut_case_tp_0 = tp  #339 (line in Coconut source)
        if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None or _coconut_case_tp_0 == ():  #339 (line in Coconut source)
            return _unit  #339 (line in Coconut source)
        if _coconut.bool():  #340 (line in Coconut source)
            return _one_of([(_is_a(a), _maker_for(a)) for a in args])  #340 (line in Coconut source)
        _coconut_case_item_6 = origin  #341 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #341 (line in Coconut source)
        _coconut_case_item_7 = args  #341 (line in Coconut source)
        if _coconut.bool():  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #341 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #341 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            elem = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            return _coconut_partial(_map, list, tuple, _list_of(_maker_for(elem)))  #341 (line in Coconut source)
        _coconut_case_item_9 = origin  #342 (line in Coconut source)
        if _coconut.bool():  #342 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #342 (line in Coconut source)
            return _tuple_of([_maker_for(a) for a in _coconut_case_args_0], tuple)  #342 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_args_1 = _coconut_sentinel  #343 (line in Coconut source)
        if _coconut_case_origin_4 in (list, _abc.Sequence, _abc.Iterable):  #343 (line in Coconut source)
            return (_list_of(_maker_for(_coconut_case_args_1[0] if _coconut_case_args_1 else int)))  #344 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_2 = _coconut_sentinel  # type: ignore  #346 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  # type: ignore  #346 (line in Coconut source)
            return _coconut_lambda_partial(_map, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (sorted, 0, False)), dict, _list_of(_maker_for(tuple[_coconut_case_args_2 or (int, int)])))  # type: ignore  #346 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_3 = _coconut_sentinel  #349 (line in Coconut source)
        if _coconut_case_origin_6 in (set, frozenset, _abc.Set):  #349 (line in Coconut source)
            return _coconut_partial(_map,  #349 (line in Coconut source)
                sorted, _coconut_case_origin_6 if  #350 (line in Coconut source)
                _coconut_case_origin_6 is set else frozenset,  #351 (line in Coconut source)
                _list_of(_maker_for(_coconut_case_args_3[0] if _coconut_case_args_3 else int)))  #352 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_4 = _coconut_sentinel  #354 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_7, type) and _union_variants(_coconut_case_origin_7):  #358 (line in Coconut source)
            return _one_of([  #359 (line in Coconut source)
                ((_coconut_complex_partial(isinstance, {1: con}, 2, ())), _data_maker(con, _coconut_case_args_4, _coconut_case_origin_7))  #360 (line in Coconut source)
                for con in _union_variants(_coconut_case_origin_7)])  #361 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #363 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #363 (line in Coconut source)
            return _data_maker(_coconut_case_origin_8, _coconut_case_args_5, _coconut_case_origin_8)  #363 (line in Coconut source)
        raise TypeError("no Function instance for " + repr(tp))  #367 (line in Coconut source)


else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": '_Maker'})  #316 (line in Coconut source)
    def _maker(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """The _Maker for a type, given its origin and arguments."""  #316 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #316 (line in Coconut source)
        if not _coconut_match_check_1:  #319 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_1 = True  #319 (line in Coconut source)
            if _coconut_match_check_1:  #319 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #319 (line in Coconut source)
                args = _coconut_match_set_name_args  #319 (line in Coconut source)
                if (defines)(origin, "__function__"):  #319 (line in Coconut source)

                    return (lambda gen: method(origin, "__function__")(*args, gen))  #320 (line in Coconut source)
                else:  #319 (line in Coconut source)
                    _coconut_match_check_1 = False  #319 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            if _coconut_match_args_len == 3:  #322 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)

                return _coconut_lambda_partial(_map,  #322 (line in Coconut source)
                    lambda x: Right(()) if x else Left(()), (_coconut_complex_partial(isinstance, {1: Right}, 2, ())), _coconut_partial(_sum, _unit, _unit))  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            if _coconut_match_args_len == 3:  #325 (line in Coconut source)
                if _coconut_match_args[0] == str:  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)

                return _coconut_lambda_partial(_map,  #325 (line in Coconut source)
                    lambda s: [ord(c) for c in s], lambda cs: "".join(_coconut.map(chr, cs)), _list_of(_integral))  #326 (line in Coconut source)

        if not _coconut_match_check_1:  #328 (line in Coconut source)
            if _coconut_match_args_len == 3:  #328 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_1 = True  #328 (line in Coconut source)
            if _coconut_match_check_1:  #328 (line in Coconut source)

                return _coconut_partial(_map, list, bytes, _bytes)  #328 (line in Coconut source)

        if not _coconut_match_check_1:  #329 (line in Coconut source)
            if _coconut_match_args_len == 3:  #329 (line in Coconut source)
                if _coconut_match_args[0] == float:  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_1 = True  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)

                return _coconut_partial(_map, _float_ratio, _from_ratio, _pair_of_ints)  #329 (line in Coconut source)

        if not _coconut_match_check_1:  #330 (line in Coconut source)
            if _coconut_match_args_len == 3:  #330 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_1 = True  #330 (line in Coconut source)
            if _coconut_match_check_1:  #330 (line in Coconut source)

                return _coconut_lambda_partial(_map,  #330 (line in Coconut source)
                    lambda x: (x.numerator, x.denominator), lambda x: _Fraction(*x), _pair_of_ints)  #331 (line in Coconut source)

        if not _coconut_match_check_1:  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_1 = True  #333 (line in Coconut source)
            if _coconut_match_check_1:  #333 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #333 (line in Coconut source)
                if origin is T.Any or origin is int:  #333 (line in Coconut source)

                    return _integral  #333 (line in Coconut source)
                else:  #333 (line in Coconut source)
                    _coconut_match_check_1 = False  #333 (line in Coconut source)

        if not _coconut_match_check_1:  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_match_check_1:  #334 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #334 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and issubclass(origin, FixedInt):  #334 (line in Coconut source)

                    return (_coconut_partial(_map, int, origin, _integral if origin._bits > 8 else _coconut_partial(_table,  #335 (line in Coconut source)
                            int(minBound(origin)), int(maxBound(origin)))))  #336 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    _coconut_match_check_1 = False  #334 (line in Coconut source)

        if not _coconut_match_check_1:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #339 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_match_check_1:  #339 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #339 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #339 (line in Coconut source)
                if origin is type(None) or tp is None or tp == ():  #339 (line in Coconut source)

                    return _unit  #339 (line in Coconut source)
                else:  #339 (line in Coconut source)
                    _coconut_match_check_1 = False  #339 (line in Coconut source)

        if not _coconut_match_check_1:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #340 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #340 (line in Coconut source)
                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                        _coconut_match_check_1 = True  #340 (line in Coconut source)
            if _coconut_match_check_1:  #340 (line in Coconut source)
                args = _coconut_match_set_name_args  #340 (line in Coconut source)

                return _coconut_tail_call_of(_one_of)([(_is_a(a), _maker_for(a)) for a in args])  #340 (line in Coconut source)

        if not _coconut_match_check_1:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 3:  #341 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #341 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #341 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut_match_temp_8[1] == Ellipsis):  #341 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_8[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_1 = True  #341 (line in Coconut source)
            if _coconut_match_check_1:  #341 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #341 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #341 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)

                return _coconut_partial(_map, list, tuple, _list_of(_maker_for(elem)))  #341 (line in Coconut source)

        if not _coconut_match_check_1:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #342 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #342 (line in Coconut source)
                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                        _coconut_match_check_1 = True  #342 (line in Coconut source)
            if _coconut_match_check_1:  #342 (line in Coconut source)
                args = _coconut_match_set_name_args  #342 (line in Coconut source)

                return _coconut_tail_call_of(_tuple_of)([_maker_for(a) for a in args], tuple)  #342 (line in Coconut source)

        if not _coconut_match_check_1:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #343 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #343 (line in Coconut source)
                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                    _coconut_match_check_1 = True  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #343 (line in Coconut source)
                args = _coconut_match_set_name_args  #343 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #343 (line in Coconut source)

                    return _coconut_tail_call_of(_list_of)(_maker_for(args[0] if args else int))  #344 (line in Coconut source)
                else:  #343 (line in Coconut source)
                    _coconut_match_check_1 = False  #343 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #346 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #346 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #346 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #346 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #346 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #346 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #346 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #346 (line in Coconut source)

                    return _coconut_lambda_partial(_map, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (sorted, 0, False)), dict, _list_of(_maker_for(tuple[args or (int, int)])))  # type: ignore  #346 (line in Coconut source)
                else:  # type: ignore  #346 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #346 (line in Coconut source)

        if not _coconut_match_check_1:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_1 = True  #349 (line in Coconut source)
            if _coconut_match_check_1:  #349 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #349 (line in Coconut source)
                args = _coconut_match_set_name_args  #349 (line in Coconut source)
                if origin in (set, frozenset, _abc.Set):  #349 (line in Coconut source)

                    return _coconut_partial(_map,  #349 (line in Coconut source)
                        sorted,  #350 (line in Coconut source)
                        origin if origin is set else frozenset,  #351 (line in Coconut source)
                        _list_of(_maker_for(args[0] if args else int)))  #352 (line in Coconut source)
                else:  #349 (line in Coconut source)
                    _coconut_match_check_1 = False  #349 (line in Coconut source)

        if not _coconut_match_check_1:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #354 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_1 = True  #354 (line in Coconut source)
            if _coconut_match_check_1:  #354 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #354 (line in Coconut source)
                args = _coconut_match_set_name_args  #354 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #358 (line in Coconut source)

                    return _coconut_tail_call_of(_one_of)(  #359 (line in Coconut source)
                        [((_coconut_complex_partial(isinstance, {1: con}, 2, ())), _data_maker(con, args, origin))  #360 (line in Coconut source)
                        for con in _union_variants(origin)])  #361 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    _coconut_match_check_1 = False  #354 (line in Coconut source)

        if not _coconut_match_check_1:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_1 = True  #363 (line in Coconut source)
            if _coconut_match_check_1:  #363 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #363 (line in Coconut source)
                args = _coconut_match_set_name_args  #363 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #363 (line in Coconut source)

                    return _coconut_tail_call_of(_data_maker)(  #363 (line in Coconut source)
                        origin, args, origin)  #364 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    _coconut_match_check_1 = False  #363 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #366 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #366 (line in Coconut source)

                raise TypeError("no Function instance for " + repr(tp))  #367 (line in Coconut source)



        if _coconut_match_check_1 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maker', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




def _is_a(tp: T.Any) -> _coconut.typing.Callable[[T.Any], bool]:  #370 (line in Coconut source)
    """Whether a value is probably of a type."""  #371 (line in Coconut source)
    _coconut_where_origin_1 = type(None) if tp is None else type_parts(tp)[0]  #373 (line in Coconut source)


    return (_coconut_complex_partial(isinstance, {1: _coconut_where_origin_1}, 2, ())) if (_coconut.isinstance)(_coconut_where_origin_1, type) else const(True)  #372 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_a)  #370 (line in Coconut source)


def _one_of(types: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], bool], _Maker])]) -> _Maker:  #376 (line in Coconut source)
    """A function of any of several types, given how to tell them apart."""  #377 (line in Coconut source)
    _coconut_where_n_2 = len(types)  #383 (line in Coconut source)


    return _coconut_lambda_partial(_map,  #378 (line in Coconut source)
        lambda x: _injected(next((i for i, (pred, _) in enumerate(types) if pred(x))), _coconut_where_n_2, x),  #379 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(_chosen, _coconut_where_n_2), (_coconut.operator.itemgetter((1)), 0, False)),  #380 (line in Coconut source)
        _sums([maker for _, maker in types]))  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #376 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _data_maker(con: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> _Maker:  #386 (line in Coconut source)
    return _coconut_tail_call_of(_tuple_of)(  #387 (line in Coconut source)
        [_maker_for(tp) for tp in field_types(con, args, owner).values()],  #388 (line in Coconut source)
        lambda xs: con(*xs))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_maker)  #386 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #394 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #394 (line in Coconut source)

@do  #393 (line in Coconut source)
@_coconut_lazy_annotated  #394 (line in Coconut source)
async def fun(tp: TypeForm[_coconut_typevar_A_2], gen: Gen[_coconut_typevar_B_3]) -> Gen[Fun[_coconut_typevar_A_2, _coconut_typevar_B_3]]:  #394 (line in Coconut source)
    """
    fun :: Function a => Gen b -> Gen (Fun a b)
    -- a function from tp to what gen generates (see function for what tp can
    --  be), which shrinks to one that's the same everywhere:
    --  Gen.fun(int, Gen.bool(False)) could shrink to {3->True, _->False}
    """  #400 (line in Coconut source)
    default = await gen  #401 (line in Coconut source)
    concrete = await function(tp, gen)  #402 (line in Coconut source)
    is_shrunk = await firstThen(False, True)  #403 (line in Coconut source)
    return pure(Fun(concrete, default, is_shrunk))  #404 (line in Coconut source)



__all__ = [  #407 (line in Coconut source)
    "Fun",  #408 (line in Coconut source)
    "applyFun",  #409 (line in Coconut source)
    "applyFun2",  #410 (line in Coconut source)
    "applyFun3",  #411 (line in Coconut source)
    "function",  #412 (line in Coconut source)
    "fun"]  #413 (line in Coconut source)
