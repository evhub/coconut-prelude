#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd236249

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/FRP/Yampa/Simulation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.Simulation: running signal functions, for real or for a test.

    list(embed(integral, deltaEncode(0.5, [1, 1, 2, 2]))) == [0, 0.5, 1.0, 2.0]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from itertools import repeat as _repeat  #8 (line in Coconut source)

from prelude import bind  #10 (line in Coconut source)
from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import Unit  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #13 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import AnySF  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import asSF  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import frozen  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Lazy  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import lazily  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #14 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import Step  #14 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    _Samples = _coconut.TypeAliasType("_Samples", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut.typing.Iterable[(_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_0]])]])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _Samples = _coconut_type_alias('_Samples', '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut.typing.Iterable[(_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_0]])]])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #16 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #19 (line in Coconut source)

@_coconut_tco  #19 (line in Coconut source)
def reactimate(  #19 (line in Coconut source)
    init: IO[_coconut_typevar_A_1], sense: _coconut.typing.Callable[[bool], IO[(_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_1]])]], actuate: _coconut.typing.Callable[[bool, _coconut_typevar_B_0], IO[bool]], sf: SF[_coconut_typevar_A_1, _coconut_typevar_B_0]  #20 (line in Coconut source)
    ) -> IO[Unit]:  #21 (line in Coconut source)
    """
    reactimate :: Monad m => m a -> (Bool -> m (DTime, Maybe a)) -> (Bool -> b -> m Bool) -> SF a b -> m ()
    -- runs a signal function, in any monad: init gives the first input, and
    --  sense the time since the last one with the next one (or Nothing if
    --  it's the same). actuate does something with each output (and with
    --  whether it could have changed), and gives True to stop
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(bind)(init, lambda x: _react_with(sense, actuate, asSF(sf).sfTF(x), x))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate)  #19 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _react_with(sense: T.Any, actuate: T.Any, output: T.Any, x: T.Any) -> T.Any:  #32 (line in Coconut source)
    y, step = output  #33 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def go_on(sensed: T.Any) -> T.Any:  #35 (line in Coconut source)
        dt, given = sensed  #36 (line in Coconut source)
        new = fromMaybe(x, given)  #37 (line in Coconut source)
        return _coconut_tail_call_of(_react_with)(sense, actuate, step(dt, new), new)  #38 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None, lambda: {"T": lambda: T})  #35 (line in Coconut source)


    return _coconut_tail_call_of((bind))(actuate(True, y), (lambda done: pure(()) if done else (bind)(sense(False), go_on)))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_react_with)  #32 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_ReactHandle(_coconut.typing.Tuple['IORef[T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #43 (line in Coconut source)
        __match_args__ = ('ref', 'actuate')  #43 (line in Coconut source)
        def __new__(cls, ref: 'IORef[T.Any]', actuate: 'T.Any') -> 'ReactHandle[_coconut.typing.Any, _coconut.typing.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def ref(self) -> 'IORef[T.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def actuate(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_ReactHandle(_coconut.typing.NamedTuple("ReactHandle", [("ref", 'IORef[T.Any]'), ("actuate", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class ReactHandle(_coconut_data_fields_ReactHandle[_coconut_typevar_A_2, _coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #43 (line in Coconut source)
    """
    newtype ReactHandle a b
    -- a signal function that's running, for when something else has the loop
    """  #47 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('ref', 'actuate')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        ref: IORef[T.Any]  #43 (line in Coconut source)
        actuate: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, actuate,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'actuate'))  #43 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #50 (line in Coconut source)

@do  #50 (line in Coconut source)
async def reactInit(  #51 (line in Coconut source)
    init: IO[_coconut_typevar_A_3], actuate: _coconut.typing.Callable[[ReactHandle[_coconut_typevar_A_3, _coconut_typevar_B_2], bool, _coconut_typevar_B_2], IO[bool]], sf: SF[_coconut_typevar_A_3, _coconut_typevar_B_2]  #52 (line in Coconut source)
    ) -> IO[ReactHandle[_coconut_typevar_A_3, _coconut_typevar_B_2]]:  #53 (line in Coconut source)
    """
    reactInit :: IO a -> (ReactHandle a b -> Bool -> b -> IO Bool) -> SF a b -> IO (ReactHandle a b)
    """  #56 (line in Coconut source)
    x = await init  #57 (line in Coconut source)
    y, step = asSF(sf).sfTF(x)  #58 (line in Coconut source)
    handle = ReactHandle(await newIORef((step, x)), actuate)  #59 (line in Coconut source)
    await actuate(handle, True, y)  #60 (line in Coconut source)
    return pure(handle)  #61 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactInit)  #50 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #64 (line in Coconut source)

@do  #64 (line in Coconut source)
async def react(handle: ReactHandle[_coconut_typevar_A_4, _coconut_typevar_B_3], sensed: (_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_4]])) -> IO[bool]:  #65 (line in Coconut source)
    """
    react :: ReactHandle a b -> (DTime, Maybe a) -> IO Bool
    -- one more input, which gives what actuate does
    """  #69 (line in Coconut source)
    dt, given = sensed  #70 (line in Coconut source)
    step, last = await readIORef(handle.ref)  #71 (line in Coconut source)
    x = fromMaybe(last, given)  #72 (line in Coconut source)
    y, after = step(dt, x)  #73 (line in Coconut source)
    await writeIORef(handle.ref, (after, x))  #74 (line in Coconut source)
    return handle.actuate(handle, True, y)  #75 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(react)  #64 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #78 (line in Coconut source)

def embed(sf: AnySF[_coconut_typevar_A_5, _coconut_typevar_B_4], samples: _Samples[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_B_4]:  #78 (line in Coconut source)
    """
    embed :: SF a b -> (a, [(DTime, Maybe a)]) -> [b]
    -- the outputs for some inputs, where each has the time since the last one.
    --  They can be infinite, so this is an iterator
    """  #83 (line in Coconut source)
    first, later = samples  #84 (line in Coconut source)

    def next_sample(state: T.Any, sample: (_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_5]])) -> T.Any:  #86 (line in Coconut source)
        ((_, step), last) = state  #87 (line in Coconut source)
        x = fromMaybe(last, sample[1])  #88 (line in Coconut source)
        return (step(sample[0], x), x)  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_sample, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "float": lambda: float, "Maybe": lambda: Maybe, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #86 (line in Coconut source)


    return (map)(lambda state: state[0][0], scan(next_sample, later, (asSF(sf).sfTF(first), first)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #78 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def embedSynch(sf: AnySF[_coconut_typevar_A_6, _coconut_typevar_B_5], samples: _Samples[_coconut_typevar_A_6]) -> SF[float, _coconut_typevar_B_5]:  #94 (line in Coconut source)
    """
    embedSynch :: SF a b -> (a, [(DTime, Maybe a)]) -> SF Double b
    -- runs it inside of another, at the speed that the input says (1 is as
    --  fast as the time outside). It stays at the last output
    """  #99 (line in Coconut source)
    first, later = samples  #100 (line in Coconut source)
    times = scan((_coconut.operator.add), map(_coconut.operator.itemgetter((0)), later), 0.0)  #101 (line in Coconut source)
    return _coconut_tail_call_of(SF)(lambda _: _synched(0, lazily(iter(zip(times, embed(sf, (first, later))))), 0, 0))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedSynch)  #94 (line in Coconut source)


def _synched(now: float, outputs: Lazy, dt: float, ratio: float) -> T.Any:  #105 (line in Coconut source)
    if ratio < 0:  #106 (line in Coconut source)
        raise ValueError(f"embedSynch: Negative ratio ({ratio}).")  #107 (line in Coconut source)
    time = now + dt * ratio  #108 (line in Coconut source)
    left = _until(time, outputs)  #109 (line in Coconut source)
    return (left()[0][1], _coconut_partial(_synched, time, left))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_synched)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _until(time: float, outputs: Lazy) -> Lazy:  #113 (line in Coconut source)
    """The outputs from the last one that's before a time, or at it."""  #114 (line in Coconut source)
    while True:  #113 (line in Coconut source)
        rest = outputs()[1]  #115 (line in Coconut source)
        following = rest()  #116 (line in Coconut source)
        if following is not None and following[0][0] <= time:  #117 (line in Coconut source)
            try:  #117 (line in Coconut source)
                _coconut_tre_check_0 = _until is _coconut_recursive_func_0  #117 (line in Coconut source)
            except _coconut.NameError:  #117 (line in Coconut source)
                _coconut_tre_check_0 = False  #117 (line in Coconut source)
            if _coconut_tre_check_0:  #117 (line in Coconut source)
                (time, outputs,) = (time, rest,)  #117 (line in Coconut source)
                continue  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                return _coconut_tail_call_of(_until)(time, rest)  #117 (line in Coconut source)
        return outputs  #117 (line in Coconut source)
        return None  #113 (line in Coconut source)


_coconut_recursive_func_0 = _until  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #113 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def deltaEncode(dt: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> _Samples[_coconut_typevar_A_7]:  #120 (line in Coconut source)
    """
    deltaEncode :: Eq a => DTime -> [a] -> (a, [(DTime, Maybe a)])
    -- samples for embed, at regular times
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(deltaEncodeBy)((_coconut.operator.eq), dt, xs)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deltaEncode)  #120 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #128 (line in Coconut source)

def deltaEncodeBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_A_8], bool], dt: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> _Samples[_coconut_typevar_A_8]:  #128 (line in Coconut source)
    """
    deltaEncodeBy :: (a -> a -> Bool) -> DTime -> [a] -> (a, [(DTime, Maybe a)])
    """  #131 (line in Coconut source)
    inputs = reiterable(xs)  #132 (line in Coconut source)
    _coconut_case_match_to_0 = inputs  #133 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_match_set_name_first = _coconut_sentinel  #134 (line in Coconut source)
        _coconut_match_set_name_later = _coconut_sentinel  #134 (line in Coconut source)
        first = _coconut_sentinel  #134 (line in Coconut source)
        later = _coconut_sentinel  #134 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #134 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_case_match_to_0)  #134 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #134 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) == 1:  #134 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_1[0]  #134 (line in Coconut source)
            _coconut_match_set_name_later = _coconut_match_temp_0  #134 (line in Coconut source)
            _coconut_case_match_check_0 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_0:  #134 (line in Coconut source)
        first = _coconut_match_set_name_first  #134 (line in Coconut source)
        later = _coconut_match_set_name_later  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            try: assert inputs is not None  #134 (line in Coconut source)
            finally: pass  #134 (line in Coconut source)
        return (first, zip(_repeat(dt), map(lambda last, x: nothing if eq(last, x) else Just(x), inputs, later)))  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        raise ValueError("deltaEncodeBy: Empty input list.")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deltaEncodeBy)  #128 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #140 (line in Coconut source)
if TYPE_CHECKING:  #140 (line in Coconut source)
    class _coconut_data_fields_FutureSF(_coconut.typing.Tuple['Step'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #140 (line in Coconut source)
        __match_args__ = ('unsafeSF',)  #140 (line in Coconut source)
        def __new__(cls, unsafeSF: 'Step') -> 'FutureSF[_coconut.typing.Any, _coconut.typing.Any]':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
        @_coconut.property  #140 (line in Coconut source)
        def unsafeSF(self) -> 'Step':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    class _coconut_data_fields_FutureSF(_coconut.typing.NamedTuple("FutureSF", [("unsafeSF", 'Step')]), _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #140 (line in Coconut source)
        __slots__ = ()  #140 (line in Coconut source)
class FutureSF(_coconut_data_fields_FutureSF[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #140 (line in Coconut source)
    """
    newtype FutureSF a b
    -- a signal function that has started
    """  #144 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('unsafeSF',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        unsafeSF: Step  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unsafeSF,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unsafeSF',))  #140 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #147 (line in Coconut source)

def evalAtZero(sf: AnySF[_coconut_typevar_A_10, _coconut_typevar_B_7], x: _coconut_typevar_A_10) -> (_coconut.typing.Tuple[_coconut_typevar_B_7, FutureSF[_coconut_typevar_A_10, _coconut_typevar_B_7]]):  #147 (line in Coconut source)
    """
    evalAtZero :: SF a b -> a -> (b, FutureSF a b)
    -- the first output, and the rest of it
    """  #151 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_step_0 = asSF(sf).sfTF(x)  #153 (line in Coconut source)


    return (_coconut_where_y_0, FutureSF(_coconut_where_step_0))  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAtZero)  #147 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #156 (line in Coconut source)

def evalAt(future: FutureSF[_coconut_typevar_A_11, _coconut_typevar_B_8], dt: float, x: _coconut_typevar_A_11) -> (_coconut.typing.Tuple[_coconut_typevar_B_8, FutureSF[_coconut_typevar_A_11, _coconut_typevar_B_8]]):  #156 (line in Coconut source)
    """
    evalAt :: FutureSF a b -> DTime -> a -> (b, FutureSF a b)
    -- the next output, that long after the last one
    """  #160 (line in Coconut source)
    _coconut_where_y_1, _coconut_where_step_1 = future.unsafeSF(dt, x)  #162 (line in Coconut source)


    return (_coconut_where_y_1, FutureSF(_coconut_where_step_1))  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAt)  #156 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #165 (line in Coconut source)

def evalFuture(sf: AnySF[_coconut_typevar_A_12, _coconut_typevar_B_9], x: _coconut_typevar_A_12, dt: float) -> (_coconut.typing.Tuple[_coconut_typevar_B_9, SF[_coconut_typevar_A_12, _coconut_typevar_B_9]]):  #165 (line in Coconut source)
    """
    evalFuture :: SF a b -> a -> DTime -> (b, SF a b)
    -- the first output, and a signal function that goes on dt later
    """  #169 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_step_2 = asSF(sf).sfTF(x)  #171 (line in Coconut source)


    return (_coconut_where_y_2, frozen(_coconut_where_step_2, dt))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalFuture)  #165 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "reactimate",  #175 (line in Coconut source)
    "ReactHandle",  #176 (line in Coconut source)
    "reactInit",  #177 (line in Coconut source)
    "react",  #178 (line in Coconut source)
    "embed",  #179 (line in Coconut source)
    "embedSynch",  #180 (line in Coconut source)
    "deltaEncode",  #181 (line in Coconut source)
    "deltaEncodeBy",  #182 (line in Coconut source)
    "FutureSF",  #183 (line in Coconut source)
    "evalAtZero",  #184 (line in Coconut source)
    "evalAt",  #185 (line in Coconut source)
    "evalFuture"]  #186 (line in Coconut source)
