#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca4e44fd

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Euterpea/IO/Audio/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.Audio.Types (the Euterpea package): signal functions, from one
stream of samples to another.

A signal function is a function of how many samples there are in a second
and an iterator of its input, to an iterator of its output. So, signals are
Coconut's lazy iterators: arr(f) is map, and what has a state is a scan.
Each sample that's taken from the output takes exactly one of the input,
after which the output's sample is found, which lets proc give a signal
function its input a sample at a time.

    envLine(0, 1, 1) * oscFixed(440)

    @proc
    async def tremolo(x: float) -> float:
        depth = await osc(sine, 0)(5)
        return x * (1 + 0.2 * depth)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import itertools as _itertools  #20 (line in Coconut source)
import math as _math  #21 (line in Coconut source)
import operator as _operator  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)

from prelude.base.classes import Monadic  #25 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)


#: samples per second, of audio and of what controls it
AudRate = 44100.0  #30 (line in Coconut source)
CtrRate = 4410.0  #31 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.typing.Tuple['SigFun[T.Any, _coconut_typevar_B_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #34 (line in Coconut source)
        __match_args__ = ('sf', 'x')  #34 (line in Coconut source)
        def __new__(cls, sf: 'SigFun[T.Any, _coconut_typevar_B_0]', x: 'T.Any'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def sf(self) -> 'SigFun[T.Any, _coconut_typevar_B_0]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def x(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.typing.NamedTuple("_Applied", [("sf", 'SigFun[T.Any, _coconut_typevar_B_0]'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class _Applied(_coconut_data_fields__Applied[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #34 (line in Coconut source)
    """A signal function and its input, to be awaited in a proc."""  #35 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('sf', 'x')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        sf: SigFun[T.Any, _coconut_typevar_B_0]  #34 (line in Coconut source)
        x: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sf, x,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_B_0]:  #37 (line in Coconut source)
        return (yield self)  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sf', 'x'))  #38 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_SigFun(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #41 (line in Coconut source)
        __match_args__ = ('run',)  #41 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_SigFun(_coconut.typing.NamedTuple("SigFun", [("run", '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class SigFun(_coconut_data_fields_SigFun[_coconut_typevar_A_0, _coconut_typevar_B_1], Monadic[_coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #41 (line in Coconut source)
    """
    type SigFun clk a b = ArrowP SF clk a b
    -- (its clock is given when it's run, so it isn't in the type). It's an
    --  Arrow and an Applicative, and + - * / work on signals and numbers
    """  #46 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('run',)  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        run: _coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_Y_0]) -> SigFun[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #49 (line in Coconut source)
        return SigFun(lambda _, xs: iter(map(func, xs)))  #49 (line in Coconut source)


    def __andThen__(  #51 (line in Coconut source)
        self, other:  #52 (line in Coconut source)
        SigFun[_coconut_typevar_B_1, _coconut_typevar_C_0]) -> SigFun[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #51 (line in Coconut source)
        return SigFun(  #51 (line in Coconut source)
            lambda rate, xs: other.run(rate, self.run(rate, xs)))  #52 (line in Coconut source)


    def __first__(self) -> SigFun[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #55 (line in Coconut source)
        def run(rate: float, pairs: T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]) -> T.Iterator[T.Any]:  #56 (line in Coconut source)
            one, other = _itertools.tee(pairs)  #57 (line in Coconut source)
            return zip(self.run(rate, map(_coconut.operator.itemgetter((0)), one)), map(_coconut.operator.itemgetter((1)), other))  #58 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #56 (line in Coconut source)


        return SigFun(run)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_1) -> SigFun[T.Any, _coconut_typevar_C_1]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(SigFun.__arr__)(const(x))  #63 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_2]) -> SigFun[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #65 (line in Coconut source)
        return SigFun(lambda rate, xs: iter(map(func, self.run(rate, xs))))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __ap__(self, other: SigFun[_coconut_typevar_A_0, T.Any]) -> SigFun[_coconut_typevar_A_0, T.Any]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_both)(call, self, other)  #67 (line in Coconut source)


    def __call__(self, x: _coconut_typevar_A_0) -> _Applied[_coconut_typevar_B_1]:  #69 (line in Coconut source)
        """What it gives for x, to be awaited in a proc."""  #70 (line in Coconut source)
        return _Applied(self, x)  #71 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #73 (line in Coconut source)
    def __add__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #73 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.add, self, other)  # type: ignore[override]  #73 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __radd__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.add, other, self)  #74 (line in Coconut source)

    @_coconut_tco  #75 (line in Coconut source)
    def __sub__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.sub, self, other)  #75 (line in Coconut source)

    @_coconut_tco  #76 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.sub, other, self)  #76 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #77 (line in Coconut source)
    def __mul__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #77 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.mul, self, other)  # type: ignore[override]  #77 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #78 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #78 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.mul, other, self)  # type: ignore[override]  #78 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.truediv, self, other)  #79 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.truediv, other, self)  #80 (line in Coconut source)

    @_coconut_tco  #81 (line in Coconut source)
    def __neg__(self) -> SigFun[_coconut_typevar_A_0, T.Any]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(lambda x: -T.cast(T.Any, x))  #81 (line in Coconut source)


    def __repr__(self) -> str:  #83 (line in Coconut source)
        return "<SigFun>"  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #83 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], one: T.Any, other: T.Any) -> SigFun[T.Any, T.Any]:  #86 (line in Coconut source)
        """A function of what two signals (or a number and a signal) are at each moment."""  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 func, one, other', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "one": 'T.Any', "other": 'T.Any', "return": 'SigFun[T.Any, T.Any]'})  #87 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """A function of what two signals (or a number and a signal) are at each moment."""  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #89 (line in Coconut source)
                func = _coconut_sentinel  #89 (line in Coconut source)
                one = _coconut_sentinel  #89 (line in Coconut source)
                other = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #89 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, SigFun)) and (_coconut.isinstance(_coconut_match_temp_1, SigFun)):  #89 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, SigFun, 'SigFun', 1)  #89 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, SigFun, 'SigFun', 1)  #89 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #89 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_2[0]  #89 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                one = _coconut_match_set_name_one  #89 (line in Coconut source)
                other = _coconut_match_set_name_other  #89 (line in Coconut source)

                def run(rate: float, xs: T.Iterator[T.Any]) -> T.Iterator[T.Any]:  #90 (line in Coconut source)
                    xs1, xs2 = _itertools.tee(xs)  #91 (line in Coconut source)
                    return iter(map(func, one(rate, xs1), other(rate, xs2)))  #92 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #90 (line in Coconut source)


                return SigFun(run)  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #95 (line in Coconut source)
                func = _coconut_sentinel  #95 (line in Coconut source)
                one = _coconut_sentinel  #95 (line in Coconut source)
                y = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("one")  #95 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SigFun):  #95 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4  #95 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_5  #95 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, SigFun, 'SigFun', 1)  #95 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6  #95 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                func = _coconut_match_set_name_func  #95 (line in Coconut source)
                one = _coconut_match_set_name_one  #95 (line in Coconut source)
                y = _coconut_match_set_name_y  #95 (line in Coconut source)

                return _coconut_tail_call_of(one.__fmap__)(lambda x: func(x, y))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #96 (line in Coconut source)
                func = _coconut_sentinel  #96 (line in Coconut source)
                x = _coconut_sentinel  #96 (line in Coconut source)
                other = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("other" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #96 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("other")  #96 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #96 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_10  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                func = _coconut_match_set_name_func  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                other = _coconut_match_set_name_other  #96 (line in Coconut source)

                return _coconut_tail_call_of(other.__fmap__)(lambda y: func(x, y))  #96 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    AudSF = _coconut.TypeAliasType("AudSF", 'SigFun[_coconut_typevar_A_1, _coconut_typevar_B_2]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    AudSF = _coconut_type_alias('AudSF', 'SigFun[_coconut_typevar_A_1, _coconut_typevar_B_2]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_2,))  #99 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    CtrSF = _coconut.TypeAliasType("CtrSF", 'SigFun[_coconut_typevar_A_2, _coconut_typevar_B_3]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_3,))  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    CtrSF = _coconut_type_alias('CtrSF', 'SigFun[_coconut_typevar_A_2, _coconut_typevar_B_3]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_3,))  #100 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #101 (line in Coconut source)
if TYPE_CHECKING:  #101 (line in Coconut source)
    Signal = _coconut.TypeAliasType("Signal", 'SigFun[_coconut_typevar_A_3, _coconut_typevar_B_4]', type_params=(_coconut_typevar_A_3, _coconut_typevar_B_4,))  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    Signal = _coconut_type_alias('Signal', 'SigFun[_coconut_typevar_A_3, _coconut_typevar_B_4]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_4,))  #101 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    Mono = _coconut.TypeAliasType("Mono", 'SigFun[Unit, float]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    Mono = _coconut_type_alias('Mono', 'SigFun[Unit, float]', _coconut.globals())  #103 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Stereo = _coconut.TypeAliasType("Stereo", 'SigFun[Unit, (_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Stereo = _coconut_type_alias('Stereo', 'SigFun[Unit, (_coconut.typing.Tuple[float, float])]', _coconut.globals())  #104 (line in Coconut source)



# What signal functions are made from:


@_coconut_tco  #110 (line in Coconut source)
def samplesUntil(seconds: T.Any, rate: float) -> int:  #110 (line in Coconut source)
    """
    How many samples there are before some time (nearly the same time as a
    sample's is that one's).
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(round(float(seconds * rate), 6))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samplesUntil)  #110 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #118 (line in Coconut source)

def source(make: _coconut.typing.Callable[[float], _coconut.typing.Iterable[_coconut_typevar_B_5]]) -> SigFun[T.Any, _coconut_typevar_B_5]:  #118 (line in Coconut source)
    """
    One whose output doesn't depend on its input, from a function of the
    number of samples in a second.
    """  #122 (line in Coconut source)
    return SigFun(lambda rate, xs: iter(map(lambda _, y: y, xs, make(rate))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(source)  #118 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #126 (line in Coconut source)

def stateful(init: _coconut_typevar_S_0, step: _coconut.typing.Callable[[float], _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_4], _coconut_typevar_S_0]], output: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_B_6]) -> SigFun[_coconut_typevar_A_4, _coconut_typevar_B_6]:  #126 (line in Coconut source)
    """
    One that has a state, which each input changes, and what it gives for
    each state.
    """  #130 (line in Coconut source)
    return SigFun(  #131 (line in Coconut source)
        lambda rate, xs: iter(  #132 (line in Coconut source)
            map(output, _itertools.islice(_itertools.accumulate(xs, step(rate), initial=init), 1, None))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateful)  #126 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #138 (line in Coconut source)

def delayed(init: _coconut_typevar_S_1, step: _coconut.typing.Callable[[float], _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_5], _coconut_typevar_S_1]]) -> SigFun[_coconut_typevar_A_5, _coconut_typevar_S_1]:  #138 (line in Coconut source)
    """
    One whose output is a state, before the input at the same time changes
    it.
    """  #142 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_A_5]) -> T.Iterator[_coconut_typevar_S_1]:  #144 (line in Coconut source)
        now, before = _itertools.tee(xs)  #145 (line in Coconut source)
        return iter(map(lambda _, state: state, now, _itertools.accumulate(before, step(rate), initial=init)))  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5, "_coconut_typevar_S_1": lambda: _coconut_typevar_S_1})  #144 (line in Coconut source)


    return SigFun(run)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayed)  #138 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def delay(init: _coconut_typevar_A_6) -> SigFun[_coconut_typevar_A_6, _coconut_typevar_A_6]:  #151 (line in Coconut source)
    """
    delay :: ArrowCircuit a => b -> a b b
    -- what the input was one sample ago
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(delayed)(init, lambda _: lambda _, x: x)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #151 (line in Coconut source)


_NEVER = object()  #159 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #162 (line in Coconut source)

def loopPre(init: _coconut_typevar_S_2, sf: SigFun[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_S_2]), (_coconut.typing.Tuple[_coconut_typevar_B_7, _coconut_typevar_S_2])]) -> SigFun[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #162 (line in Coconut source)
    """
    loopPre :: s -> SigFun clk (a, s) (b, s) -> SigFun clk a b
    -- feeds back the second part of its output, one sample later (this is
    --  how to write rec and delay)
    """  #167 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_A_7]) -> T.Iterator[_coconut_typevar_B_7]:  #169 (line in Coconut source)
        fed_back: T.List[_coconut_typevar_S_2] = [init,]  #170 (line in Coconut source)

        def note(output: (_coconut.typing.Tuple[_coconut_typevar_B_7, _coconut_typevar_S_2])) -> _coconut_typevar_B_7:  #172 (line in Coconut source)
            fed_back.append(output[1])  # NOQA (what the next sample gets)  #173 (line in Coconut source)
            return output[0]  #174 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_B_7": lambda: _coconut_typevar_B_7, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #172 (line in Coconut source)


        return iter(map(note, sf.run(rate, zip(xs, iter(fed_back.pop, _NEVER)))))  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7, "_coconut_typevar_B_7": lambda: _coconut_typevar_B_7})  #169 (line in Coconut source)


    return SigFun(run)  #178 (line in Coconut source)


# Arrow notation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopPre)  #162 (line in Coconut source)


def _started(rate: float, sf: SigFun[T.Any, T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #184 (line in Coconut source)
    """A signal function that's running, as a function of its next input."""  #185 (line in Coconut source)
    waiting: T.List[T.Any] = []  #186 (line in Coconut source)
    outputs = sf.run(rate, iter(waiting.pop, _NEVER))  #187 (line in Coconut source)

    def after(x: T.Any) -> T.Any:  #189 (line in Coconut source)
        waiting.append(x)  # NOQA (taken as the output is)  #190 (line in Coconut source)
        return next(outputs)  #191 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"T": lambda: T})  #189 (line in Coconut source)


    return after  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #184 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _moment(  #196 (line in Coconut source)
    rate: float, running: T.List[_coconut.typing.Callable[[T.Any], T.Any]], moment: T.Coroutine[T.Any, T.Any, T.Any], i: int, answer: T.Any  #197 (line in Coconut source)
    ) -> T.Any:  #198 (line in Coconut source)
    """The rest of one moment: each thing that's awaited goes on from the one in the same place before."""  #199 (line in Coconut source)
    while True:  #196 (line in Coconut source)
        try:  #200 (line in Coconut source)
            applied = moment.send(answer)  #201 (line in Coconut source)
        except StopIteration as done:  #202 (line in Coconut source)
            return done.value  #203 (line in Coconut source)
        if i == len(running):  #204 (line in Coconut source)
            running.append(_started(rate, applied.sf))  # NOQA (it's kept for the next moments)  #205 (line in Coconut source)
        try:  #206 (line in Coconut source)
            _coconut_tre_check_0 = _moment is _coconut_recursive_func_0  #206 (line in Coconut source)
        except _coconut.NameError:  #206 (line in Coconut source)
            _coconut_tre_check_0 = False  #206 (line in Coconut source)
        if _coconut_tre_check_0:  #206 (line in Coconut source)
            (rate, running, moment, i, answer,) = (rate, running, moment, i + 1, running[i](applied.x),)  #206 (line in Coconut source)
            continue  #206 (line in Coconut source)
        else:  #206 (line in Coconut source)
            return _coconut_tail_call_of(_moment)(rate, running, moment, i + 1, running[i](applied.x))  #206 (line in Coconut source)
        return None  #196 (line in Coconut source)


_coconut_recursive_func_0 = _moment  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moment)  #196 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #209 (line in Coconut source)

def proc(func: _coconut.typing.Callable[[_coconut_typevar_X_1], T.Coroutine[T.Any, T.Any, _coconut_typevar_Y_1]]) -> SigFun[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #209 (line in Coconut source)
    """
    -- arrow notation: a signal function from an async function, which
    --  describes one sample. In it, y = await sf(x) is y <- sf -< x. Every
    --  sample has to reach the same signal functions, in the same order
    """  #214 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_X_1]) -> T.Iterator[_coconut_typevar_Y_1]:  #216 (line in Coconut source)
        running: T.List[_coconut.typing.Callable[[T.Any], T.Any]] = []  #217 (line in Coconut source)
        return iter(map(lambda x: _moment(rate, running, func(x), 0, None), xs))  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_X_1": lambda: _coconut_typevar_X_1, "_coconut_typevar_Y_1": lambda: _coconut_typevar_Y_1})  #216 (line in Coconut source)


    return SigFun(run)  #220 (line in Coconut source)


# Samples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #209 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    def mix(x: T.Any, y: T.Any) -> T.Any:  #226 (line in Coconut source)
        """
    mix :: AudioSample a => a -> a -> a
    -- a sample is a number, or a tuple of one for each channel
    """  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #226 (line in Coconut source)
    def mix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    mix :: AudioSample a => a -> a -> a
    -- a sample is a number, or a tuple of one for each channel
    """  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #226 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #232 (line in Coconut source)
                x = _coconut_sentinel  #232 (line in Coconut source)
                y = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #232 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #232 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, tuple):  #232 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #232 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, tuple):  #232 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)
                y = _coconut_match_set_name_y  #232 (line in Coconut source)
# (what's silent can be 0 for any number of channels)
                return tuple((a + b for a, b in zip(x, y)))  #232 (line in Coconut source)


        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #234 (line in Coconut source)
                x = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], tuple):  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)

                return x  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #235 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #235 (line in Coconut source)
                y = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #235 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, tuple):  #235 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                y = _coconut_match_set_name_y  #235 (line in Coconut source)

                return y  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #236 (line in Coconut source)
                x = _coconut_sentinel  #236 (line in Coconut source)
                y = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #236 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_15  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)
                y = _coconut_match_set_name_y  #236 (line in Coconut source)

                return x + y  #236 (line in Coconut source)



        if _coconut_match_check_1 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mix:', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




def collapse(x: T.Any) -> _coconut.typing.Sequence[float]:  #239 (line in Coconut source)
    """
    collapse :: AudioSample a => a -> [Double]
    """  #242 (line in Coconut source)
    return x if (isinstance)(x, tuple) else (x,)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapse)  #239 (line in Coconut source)


def numChans(x: T.Any) -> int:  #246 (line in Coconut source)
    """
    numChans :: AudioSample a => a -> Int
    """  #249 (line in Coconut source)
    return len(collapse(x))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numChans)  #246 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "AudRate",  #254 (line in Coconut source)
    "CtrRate",  #255 (line in Coconut source)
    "SigFun",  #256 (line in Coconut source)
    "AudSF",  #257 (line in Coconut source)
    "CtrSF",  #258 (line in Coconut source)
    "Signal",  #259 (line in Coconut source)
    "Mono",  #260 (line in Coconut source)
    "Stereo",  #261 (line in Coconut source)
    "samplesUntil",  #262 (line in Coconut source)
    "source",  #263 (line in Coconut source)
    "stateful",  #264 (line in Coconut source)
    "delayed",  #265 (line in Coconut source)
    "delay",  #266 (line in Coconut source)
    "loopPre",  #267 (line in Coconut source)
    "proc",  #268 (line in Coconut source)
    "mix",  #269 (line in Coconut source)
    "collapse",  #270 (line in Coconut source)
    "numChans"]  #271 (line in Coconut source)
