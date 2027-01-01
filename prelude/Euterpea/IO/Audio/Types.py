#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x753edf1f

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import itertools as _itertools  #20 (line in Coconut source)
import math as _math  #21 (line in Coconut source)
import operator as _operator  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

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
    class _coconut_data_fields__Applied(_coconut.NamedTuple("_Applied", [("sf", 'SigFun[T.Any, _coconut_typevar_B_0]'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        sf: SigFun[T.Any, _coconut_typevar_B_0]  #34 (line in Coconut source)
        x: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sf, x,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_B_0]:  #37 (line in Coconut source)
        return (yield self)  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sf', 'x'))  #38 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_SigFun(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #41 (line in Coconut source)
        __match_args__ = ('run',)  #41 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_SigFun(_coconut.NamedTuple("SigFun", [("run", '_coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_1]):  #41 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        run: _coconut.typing.Callable[[float, T.Iterator[_coconut_typevar_A_0]], T.Iterator[_coconut_typevar_B_1]]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #41 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #41 (line in Coconut source)
        __iter_getitem__ = None  #41 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_Y_0]) -> SigFun[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #49 (line in Coconut source)
        return SigFun(  #49 (line in Coconut source)
            lambda _, xs: iter(map(func, xs)))  #50 (line in Coconut source)


    def __andThen__(  #53 (line in Coconut source)
        self, other:  #54 (line in Coconut source)
        SigFun[_coconut_typevar_B_1, _coconut_typevar_C_0]) -> SigFun[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #53 (line in Coconut source)
        return SigFun(  #53 (line in Coconut source)
            lambda rate, xs: other.run(rate, self.run(rate, xs)))  #54 (line in Coconut source)


    def __first__(self) -> SigFun[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #57 (line in Coconut source)
        def run(rate: float, pairs: T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]) -> T.Iterator[T.Any]:  #58 (line in Coconut source)
            one, other = _itertools.tee(pairs)  #59 (line in Coconut source)
            return zip(self.run(rate, map(_coconut.operator.itemgetter((0)), one)), map(_coconut.operator.itemgetter((1)), other))  #60 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut": lambda: _coconut, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #58 (line in Coconut source)


        return SigFun(run)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_1) -> SigFun[T.Any, _coconut_typevar_C_1]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(SigFun.__arr__)(const(x))  #65 (line in Coconut source)


    def __fmap__(  #67 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_2]) -> SigFun[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #68 (line in Coconut source)
        return SigFun(  #67 (line in Coconut source)
            lambda rate, xs: iter(map(func, self.run(rate, xs))))  #68 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __ap__(  #71 (line in Coconut source)
        self,  #72 (line in Coconut source)
        other: SigFun[_coconut_typevar_A_0, T.Any]  #73 (line in Coconut source)
        ) -> SigFun[_coconut_typevar_A_0, T.Any]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_both)(call, self, other)  #74 (line in Coconut source)


    def __call__(self, x: _coconut_typevar_A_0) -> _Applied[_coconut_typevar_B_1]:  #76 (line in Coconut source)
        """What it gives for x, to be awaited in a proc."""  #77 (line in Coconut source)
        return _Applied(self, x)  #78 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #80 (line in Coconut source)
    def __add__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #80 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.add, self, other)  # type: ignore[override]  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __radd__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_both)(  #82 (line in Coconut source)
            _operator.add, other, self)  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __sub__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_both)(  #86 (line in Coconut source)
            _operator.sub, self, other)  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_both)(  #90 (line in Coconut source)
            _operator.sub, other, self)  #91 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #94 (line in Coconut source)
    def __mul__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #94 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.mul, self, other)  # type: ignore[override]  #94 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #95 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #95 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_operator.mul, other, self)  # type: ignore[override]  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_both)(  #97 (line in Coconut source)
            _operator.truediv, self, other)  #98 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> SigFun[_coconut_typevar_A_0, T.Any]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_both)(  #101 (line in Coconut source)
            _operator.truediv, other, self)  #102 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __neg__(self) -> SigFun[_coconut_typevar_A_0, T.Any]:  #105 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(lambda x: -T.cast(T.Any, x))  #105 (line in Coconut source)


    def __repr__(self) -> str:  #107 (line in Coconut source)
        return "<SigFun>"  #107 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #107 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], one: T.Any, other: T.Any) -> SigFun[T.Any, T.Any]:  #110 (line in Coconut source)
        """A function of what two signals (or a number and a signal) are at each moment."""  #110 (line in Coconut source)

        _coconut_case_item_0 = one  #113 (line in Coconut source)
        _coconut_case_item_1 = other  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, SigFun)  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SigFun)  #113 (line in Coconut source)
            _coconut_case_one_0 = _coconut_case_item_0.run  #113 (line in Coconut source)
            _coconut_case_other_0 = _coconut_case_item_1.run  #113 (line in Coconut source)
            def run(rate: float, xs: T.Iterator[T.Any]) -> T.Iterator[T.Any]:  #114 (line in Coconut source)
                xs1, xs2 = _itertools.tee(xs)  #115 (line in Coconut source)
                return iter(map(func, _coconut_case_one_0(rate, xs1), _coconut_case_other_0(rate, xs2)))  #116 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #114 (line in Coconut source)


            return SigFun(run)  #118 (line in Coconut source)
        if _coconut.isinstance(one, SigFun):  #119 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_case_one_1 = one  #119 (line in Coconut source)
            return _coconut_case_one_1.__fmap__(lambda x: func(x, _coconut_case_y_0))  #119 (line in Coconut source)
        _coconut_case_x_0 = one  #120 (line in Coconut source)
        return other.__fmap__(lambda y: func(_coconut_case_x_0, y))  #120 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 func, one, other', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "one": 'T.Any', "other": 'T.Any', "return": 'SigFun[T.Any, T.Any]'})  #110 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """A function of what two signals (or a number and a signal) are at each moment."""  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #113 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, SigFun)) and (_coconut.isinstance(_coconut_match_temp_1, SigFun)):  #113 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, SigFun, 'SigFun', 1)  #113 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, SigFun, 'SigFun', 1)  #113 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #113 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_2[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)
                one = _coconut_match_set_name_one  #113 (line in Coconut source)
                other = _coconut_match_set_name_other  #113 (line in Coconut source)

                def run(rate: float, xs: T.Iterator[T.Any]) -> T.Iterator[T.Any]:  #114 (line in Coconut source)
                    xs1, xs2 = _itertools.tee(xs)  #115 (line in Coconut source)
                    return iter(map(func, one(rate, xs1), other(rate, xs2)))  #116 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T})  #114 (line in Coconut source)


                return SigFun(run)  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #119 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("one")  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SigFun):  #119 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4  #119 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_5  #119 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, SigFun, 'SigFun', 1)  #119 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6  #119 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                func = _coconut_match_set_name_func  #119 (line in Coconut source)
                one = _coconut_match_set_name_one  #119 (line in Coconut source)
                y = _coconut_match_set_name_y  #119 (line in Coconut source)

                return _coconut_tail_call_of(one.__fmap__)(lambda x: func(x, y))  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("other" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #120 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("other")  #120 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #120 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_10  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                func = _coconut_match_set_name_func  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                other = _coconut_match_set_name_other  #120 (line in Coconut source)

                return _coconut_tail_call_of(other.__fmap__)(lambda y: func(x, y))  #120 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #123 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    AudSF = _coconut.TypeAliasType("AudSF", 'SigFun[_coconut_typevar_A_1, _coconut_typevar_B_2]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    AudSF = _coconut_type_alias('AudSF', 'SigFun[_coconut_typevar_A_1, _coconut_typevar_B_2]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_2,))  #123 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #124 (line in Coconut source)
if TYPE_CHECKING:  #124 (line in Coconut source)
    CtrSF = _coconut.TypeAliasType("CtrSF", 'SigFun[_coconut_typevar_A_2, _coconut_typevar_B_3]', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_3,))  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    CtrSF = _coconut_type_alias('CtrSF', 'SigFun[_coconut_typevar_A_2, _coconut_typevar_B_3]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_3,))  #124 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #125 (line in Coconut source)
if TYPE_CHECKING:  #125 (line in Coconut source)
    Signal = _coconut.TypeAliasType("Signal", 'SigFun[_coconut_typevar_A_3, _coconut_typevar_B_4]', type_params=(_coconut_typevar_A_3, _coconut_typevar_B_4,))  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    Signal = _coconut_type_alias('Signal', 'SigFun[_coconut_typevar_A_3, _coconut_typevar_B_4]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_4,))  #125 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    Mono = _coconut.TypeAliasType("Mono", 'SigFun[Unit, float]')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Mono = _coconut_type_alias('Mono', 'SigFun[Unit, float]', _coconut.globals())  #127 (line in Coconut source)

if TYPE_CHECKING:  #128 (line in Coconut source)
    Stereo = _coconut.TypeAliasType("Stereo", 'SigFun[Unit, (_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    Stereo = _coconut_type_alias('Stereo', 'SigFun[Unit, (_coconut.typing.Tuple[float, float])]', _coconut.globals())  #128 (line in Coconut source)



# What signal functions are made from:


@_coconut_tco  #134 (line in Coconut source)
def samplesUntil(seconds: T.Any, rate: float) -> int:  #134 (line in Coconut source)
    """
    How many samples there are before some time (nearly the same time as a
    sample's is that one's).
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(round(float(seconds * rate), 6))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samplesUntil)  #134 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #142 (line in Coconut source)

def source(make: _coconut.typing.Callable[[float], _coconut.typing.Iterable[_coconut_typevar_B_5]]) -> SigFun[T.Any, _coconut_typevar_B_5]:  #142 (line in Coconut source)
    """
    One whose output doesn't depend on its input, from a function of the
    number of samples in a second.
    """  #146 (line in Coconut source)
    return SigFun(lambda rate, xs: iter(map(lambda _, y: y, xs, make(rate))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(source)  #142 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #150 (line in Coconut source)

def stateful(  #150 (line in Coconut source)
    init: _coconut_typevar_S_0,  #151 (line in Coconut source)
    step: _coconut.typing.Callable[[float], _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_4], _coconut_typevar_S_0]],  #152 (line in Coconut source)
    output: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_B_6]  #153 (line in Coconut source)
    ) -> SigFun[_coconut_typevar_A_4, _coconut_typevar_B_6]:  #154 (line in Coconut source)
    """
    One that has a state, which each input changes, and what it gives for
    each state.
    """  #158 (line in Coconut source)
    return SigFun(  #159 (line in Coconut source)
        lambda rate, xs: iter(  #160 (line in Coconut source)
            map(  #161 (line in Coconut source)
                output,  #162 (line in Coconut source)
                _itertools.islice(  #163 (line in Coconut source)
                    _itertools.accumulate(xs, step(rate), initial=init), 1, None))))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateful)  #150 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #171 (line in Coconut source)

def delayed(init: _coconut_typevar_S_1, step: _coconut.typing.Callable[[float], _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_5], _coconut_typevar_S_1]]) -> SigFun[_coconut_typevar_A_5, _coconut_typevar_S_1]:  #171 (line in Coconut source)
    """
    One whose output is a state, before the input at the same time changes
    it.
    """  #175 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_A_5]) -> T.Iterator[_coconut_typevar_S_1]:  #177 (line in Coconut source)
        now, before = _itertools.tee(xs)  #178 (line in Coconut source)
        return iter(  #179 (line in Coconut source)
            map(  #180 (line in Coconut source)
                lambda _, state: state,  #181 (line in Coconut source)
                now,  #182 (line in Coconut source)
                _itertools.accumulate(before, step(rate), initial=init)))  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5, "_coconut_typevar_S_1": lambda: _coconut_typevar_S_1})  #177 (line in Coconut source)


    return SigFun(run)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayed)  #171 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def delay(init: _coconut_typevar_A_6) -> SigFun[_coconut_typevar_A_6, _coconut_typevar_A_6]:  #190 (line in Coconut source)
    """
    delay :: ArrowCircuit a => b -> a b b
    -- what the input was one sample ago
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(delayed)(init, lambda _: lambda _, x: x)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #190 (line in Coconut source)


_NEVER = object()  #198 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #201 (line in Coconut source)

def loopPre(init: _coconut_typevar_S_2, sf: SigFun[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_S_2]), (_coconut.typing.Tuple[_coconut_typevar_B_7, _coconut_typevar_S_2])]) -> SigFun[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #201 (line in Coconut source)
    """
    loopPre :: s -> SigFun clk (a, s) (b, s) -> SigFun clk a b
    -- feeds back the second part of its output, one sample later (this is
    --  how to write rec and delay)
    """  #206 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_A_7]) -> T.Iterator[_coconut_typevar_B_7]:  #208 (line in Coconut source)
        fed_back: T.List[_coconut_typevar_S_2] = [init,]  #209 (line in Coconut source)

        def note(output: (_coconut.typing.Tuple[_coconut_typevar_B_7, _coconut_typevar_S_2])) -> _coconut_typevar_B_7:  #211 (line in Coconut source)
            fed_back.append(output[1])  # NOQA (what the next sample gets)  #212 (line in Coconut source)
            return output[0]  #213 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_B_7": lambda: _coconut_typevar_B_7, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #211 (line in Coconut source)


        return iter(map(note, sf.run(rate, zip(xs, iter(fed_back.pop, _NEVER)))))  #215 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7, "_coconut_typevar_B_7": lambda: _coconut_typevar_B_7})  #208 (line in Coconut source)


    return SigFun(run)  #217 (line in Coconut source)


# Arrow notation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopPre)  #201 (line in Coconut source)


def _started(rate: float, sf: SigFun[T.Any, T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #223 (line in Coconut source)
    """A signal function that's running, as a function of its next input."""  #224 (line in Coconut source)
    waiting: T.List[T.Any] = []  #225 (line in Coconut source)
    outputs = sf.run(rate, iter(waiting.pop, _NEVER))  #226 (line in Coconut source)

    def after(x: T.Any) -> T.Any:  #228 (line in Coconut source)
        waiting.append(x)  # NOQA (taken as the output is)  #229 (line in Coconut source)
        return next(outputs)  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"T": lambda: T})  #228 (line in Coconut source)


    return after  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #223 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _moment(  #235 (line in Coconut source)
    rate: float,  #236 (line in Coconut source)
    running: T.List[_coconut.typing.Callable[[T.Any], T.Any]],  #237 (line in Coconut source)
    moment: T.Coroutine[T.Any, T.Any, T.Any],  #238 (line in Coconut source)
    i: int,  #239 (line in Coconut source)
    answer: T.Any  #240 (line in Coconut source)
    ) -> T.Any:  #241 (line in Coconut source)
    """The rest of one moment: each thing that's awaited goes on from the one in the same place before."""  #242 (line in Coconut source)
    while True:  #235 (line in Coconut source)
        try:  #243 (line in Coconut source)
            applied = moment.send(answer)  #244 (line in Coconut source)
        except StopIteration as done:  #245 (line in Coconut source)
            return done.value  #246 (line in Coconut source)
        if i == len(running):  #247 (line in Coconut source)
            running.append(_started(rate, applied.sf))  # NOQA (it's kept for the next moments)  #248 (line in Coconut source)
        try:  #249 (line in Coconut source)
            _coconut_tre_check_0 = _moment is _coconut_recursive_func_0  #249 (line in Coconut source)
        except _coconut.NameError:  #249 (line in Coconut source)
            _coconut_tre_check_0 = False  #249 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #249 (line in Coconut source)
            (rate, running, moment, i, answer,) = (rate, running, moment, i + 1, running[i](applied.x),)  #249 (line in Coconut source)
            continue  #249 (line in Coconut source)
        else:  #249 (line in Coconut source)
            return _coconut_tail_call_of(_moment)(rate, running, moment, i + 1, running[i](applied.x))  #249 (line in Coconut source)
        return None  #235 (line in Coconut source)


_coconut_recursive_func_0 = _moment  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moment)  #235 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #252 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #252 (line in Coconut source)

def proc(func: _coconut.typing.Callable[[_coconut_typevar_X_1], T.Coroutine[T.Any, T.Any, _coconut_typevar_Y_1]]) -> SigFun[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #252 (line in Coconut source)
    """
    -- arrow notation: a signal function from an async function, which
    --  describes one sample. In it, y = await sf(x) is y <- sf -< x. Every
    --  sample has to reach the same signal functions, in the same order
    """  #257 (line in Coconut source)

    def run(rate: float, xs: T.Iterator[_coconut_typevar_X_1]) -> T.Iterator[_coconut_typevar_Y_1]:  #259 (line in Coconut source)
        running: T.List[_coconut.typing.Callable[[T.Any], T.Any]] = []  #260 (line in Coconut source)
        return iter(map(lambda x: _moment(rate, running, func(x), 0, None), xs))  #261 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"float": lambda: float, "T": lambda: T, "_coconut_typevar_X_1": lambda: _coconut_typevar_X_1, "_coconut_typevar_Y_1": lambda: _coconut_typevar_Y_1})  #259 (line in Coconut source)


    return SigFun(run)  #263 (line in Coconut source)


# Samples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #252 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    def mix(x: T.Any, y: T.Any) -> T.Any:  #269 (line in Coconut source)
        """
    mix :: AudioSample a => a -> a -> a
    -- a sample is a number, or a tuple of one for each channel
    """  #269 (line in Coconut source)

        _coconut_case_item_2 = x  #275 (line in Coconut source)
        _coconut_case_item_3 = y  #275 (line in Coconut source)
        if _coconut.bool():  #275 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, tuple)  #275 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, tuple)  #275 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_2  #275 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_3  #275 (line in Coconut source)
            return tuple((a + b for a, b in zip(_coconut_case_x_1, _coconut_case_y_1)))  #275 (line in Coconut source)
        # (what's silent can be 0 for any number of channels)
        if _coconut.isinstance(x, tuple):  #277 (line in Coconut source)
            _coconut_case_x_2 = x  #277 (line in Coconut source)
            return _coconut_case_x_2  #277 (line in Coconut source)
        if _coconut.isinstance(y, tuple):  #278 (line in Coconut source)
            _coconut_case_y_2 = y  #278 (line in Coconut source)
            return _coconut_case_y_2  #278 (line in Coconut source)
        return x + y  #279 (line in Coconut source)


else:  #269 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #269 (line in Coconut source)
    def mix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)
        """
    mix :: AudioSample a => a -> a -> a
    -- a sample is a number, or a tuple of one for each channel
    """  #269 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #269 (line in Coconut source)
        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #275 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, tuple):  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #275 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_12, tuple):  #275 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)
                y = _coconut_match_set_name_y  #275 (line in Coconut source)

                return tuple((a + b for a, b in zip(x, y)))  #275 (line in Coconut source)


        if not _coconut_match_check_1:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], tuple):  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_1 = True  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)

                return x  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #278 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, tuple):  #278 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                y = _coconut_match_set_name_y  #278 (line in Coconut source)

                return y  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #279 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #279 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_15  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)
                y = _coconut_match_set_name_y  #279 (line in Coconut source)

                return x + y  #279 (line in Coconut source)



        if _coconut_match_check_1 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mix', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




def collapse(x: T.Any) -> _coconut.typing.Sequence[float]:  #282 (line in Coconut source)
    """
    collapse :: AudioSample a => a -> [Double]
    """  #285 (line in Coconut source)
    return x if (_coconut.isinstance)(x, tuple) else (x,)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapse)  #282 (line in Coconut source)


def numChans(x: T.Any) -> int:  #289 (line in Coconut source)
    """
    numChans :: AudioSample a => a -> Int
    """  #292 (line in Coconut source)
    return len(collapse(x))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numChans)  #289 (line in Coconut source)


__all__ = [  #296 (line in Coconut source)
    "AudRate",  #297 (line in Coconut source)
    "CtrRate",  #298 (line in Coconut source)
    "SigFun",  #299 (line in Coconut source)
    "AudSF",  #300 (line in Coconut source)
    "CtrSF",  #301 (line in Coconut source)
    "Signal",  #302 (line in Coconut source)
    "Mono",  #303 (line in Coconut source)
    "Stereo",  #304 (line in Coconut source)
    "samplesUntil",  #305 (line in Coconut source)
    "source",  #306 (line in Coconut source)
    "stateful",  #307 (line in Coconut source)
    "delayed",  #308 (line in Coconut source)
    "delay",  #309 (line in Coconut source)
    "loopPre",  #310 (line in Coconut source)
    "proc",  #311 (line in Coconut source)
    "mix",  #312 (line in Coconut source)
    "collapse",  #313 (line in Coconut source)
    "numChans"]  #314 (line in Coconut source)
