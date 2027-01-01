#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93bc991d

# Compiled with Coconut version 3.4.0-post_dev142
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

@_coconut_tco  #31 (line in Coconut source)
def reactimate(  #19 (line in Coconut source)
    init: IO[_coconut_typevar_A_1],  #20 (line in Coconut source)
    sense: _coconut.typing.Callable[[bool], IO[(_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_1]])]],  #21 (line in Coconut source)
    actuate: _coconut.typing.Callable[[bool, _coconut_typevar_B_0], IO[bool]],  #22 (line in Coconut source)
    sf: SF[_coconut_typevar_A_1, _coconut_typevar_B_0]  #23 (line in Coconut source)
    ) -> IO[Unit]:  #24 (line in Coconut source)
    """
    reactimate :: Monad m => m a -> (Bool -> m (DTime, Maybe a)) -> (Bool -> b -> m Bool) -> SF a b -> m ()
    -- runs a signal function, in any monad: init gives the first input, and
    --  sense the time since the last one with the next one (or Nothing if
    --  it's the same). actuate does something with each output (and with
    --  whether it could have changed), and gives True to stop
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(bind)(init, lambda x: _react_with(sense, actuate, asSF(sf).sfTF(x), x))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate)  #19 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _react_with(sense: T.Any, actuate: T.Any, output: T.Any, x: T.Any) -> T.Any:  #35 (line in Coconut source)
    y, step = output  #36 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def go_on(sensed: T.Any) -> T.Any:  #38 (line in Coconut source)
        dt, given = sensed  #39 (line in Coconut source)
        new = fromMaybe(x, given)  #40 (line in Coconut source)
        return _coconut_tail_call_of(_react_with)(sense, actuate, step(dt, new), new)  #41 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None, lambda: {"T": lambda: T})  #38 (line in Coconut source)


    return _coconut_tail_call_of((bind))(actuate(True, y),  #43 (line in Coconut source)
        (lambda done: pure(()) if done else (bind)(sense(False), go_on)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_react_with)  #35 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_ReactHandle(_coconut.typing.Tuple['IORef[T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #48 (line in Coconut source)
        __match_args__ = ('ref', 'actuate')  #48 (line in Coconut source)
        def __new__(cls, ref: 'IORef[T.Any]', actuate: 'T.Any') -> 'ReactHandle[_coconut.typing.Any, _coconut.typing.Any]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def ref(self) -> 'IORef[T.Any]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def actuate(self) -> 'T.Any':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_ReactHandle(_coconut.NamedTuple("ReactHandle", [("ref", 'IORef[T.Any]'), ("actuate", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class ReactHandle(_coconut_data_fields_ReactHandle[_coconut_typevar_A_2, _coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #48 (line in Coconut source)
    """
    newtype ReactHandle a b
    -- a signal function that's running, for when something else has the loop
    """  #52 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('ref', 'actuate')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        ref: IORef[T.Any]  #48 (line in Coconut source)
        actuate: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, actuate,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'actuate'))  #48 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #56 (line in Coconut source)

@do  #55 (line in Coconut source)
@_coconut_lazy_annotated  #56 (line in Coconut source)
async def reactInit(  #56 (line in Coconut source)
    init: IO[_coconut_typevar_A_3],  #57 (line in Coconut source)
    actuate: _coconut.typing.Callable[[ReactHandle[_coconut_typevar_A_3, _coconut_typevar_B_2], bool, _coconut_typevar_B_2], IO[bool]],  #58 (line in Coconut source)
    sf: SF[_coconut_typevar_A_3, _coconut_typevar_B_2]  #59 (line in Coconut source)
    ) -> IO[ReactHandle[_coconut_typevar_A_3, _coconut_typevar_B_2]]:  #60 (line in Coconut source)
    """
    reactInit :: IO a -> (ReactHandle a b -> Bool -> b -> IO Bool) -> SF a b -> IO (ReactHandle a b)
    """  #63 (line in Coconut source)
    x = await init  #64 (line in Coconut source)
    y, step = asSF(sf).sfTF(x)  #65 (line in Coconut source)
    handle = ReactHandle(await newIORef((step, x)), actuate)  #66 (line in Coconut source)
    await actuate(handle, True, y)  #67 (line in Coconut source)
    return pure(handle)  #68 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #72 (line in Coconut source)

@do  #71 (line in Coconut source)
@_coconut_lazy_annotated  #72 (line in Coconut source)
async def react(handle: ReactHandle[_coconut_typevar_A_4, _coconut_typevar_B_3], sensed: (_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_4]])) -> IO[bool]:  #72 (line in Coconut source)
    """
    react :: ReactHandle a b -> (DTime, Maybe a) -> IO Bool
    -- one more input, which gives what actuate does
    """  #76 (line in Coconut source)
    dt, given = sensed  #77 (line in Coconut source)
    step, last = await readIORef(handle.ref)  #78 (line in Coconut source)
    x = fromMaybe(last, given)  #79 (line in Coconut source)
    y, after = step(dt, x)  #80 (line in Coconut source)
    await writeIORef(handle.ref, (after, x))  #81 (line in Coconut source)
    return handle.actuate(handle, True, y)  #82 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #85 (line in Coconut source)

def embed(sf: AnySF[_coconut_typevar_A_5, _coconut_typevar_B_4], samples: _Samples[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_B_4]:  #85 (line in Coconut source)
    """
    embed :: SF a b -> (a, [(DTime, Maybe a)]) -> [b]
    -- the outputs for some inputs, where each has the time since the last one.
    --  They can be infinite, so this is an iterator
    """  #90 (line in Coconut source)
    first, later = samples  #91 (line in Coconut source)

    def next_sample(state: T.Any, sample: (_coconut.typing.Tuple[float, Maybe[_coconut_typevar_A_5]])) -> T.Any:  #93 (line in Coconut source)
        ((_, step), last) = state  #94 (line in Coconut source)
        x = fromMaybe(last, sample[1])  #95 (line in Coconut source)
        return (step(sample[0], x), x)  #96 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_sample, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "float": lambda: float, "Maybe": lambda: Maybe, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #93 (line in Coconut source)


    return (map)(  #98 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj[0][0]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (0)))),  #99 (line in Coconut source)
        scan(next_sample, later, (asSF(sf).sfTF(first), first)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #85 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def embedSynch(sf: AnySF[_coconut_typevar_A_6, _coconut_typevar_B_5], samples: _Samples[_coconut_typevar_A_6]) -> SF[float, _coconut_typevar_B_5]:  #103 (line in Coconut source)
    """
    embedSynch :: SF a b -> (a, [(DTime, Maybe a)]) -> SF Double b
    -- runs it inside of another, at the speed that the input says (1 is as
    --  fast as the time outside). It stays at the last output
    """  #108 (line in Coconut source)
    first, later = samples  #109 (line in Coconut source)
    times = scan((_coconut.operator.add), map(_coconut.operator.itemgetter((0)), later), 0.0)  #110 (line in Coconut source)
    return _coconut_tail_call_of(SF)(  #111 (line in Coconut source)
        lambda _: _synched(0, lazily(iter(zip(times, embed(sf, (first, later))))), 0, 0))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedSynch)  #103 (line in Coconut source)


def _synched(now: float, outputs: Lazy, dt: float, ratio: float) -> T.Any:  #116 (line in Coconut source)
    if ratio < 0:  #117 (line in Coconut source)
        raise ValueError(f"embedSynch: Negative ratio ({ratio}).")  #118 (line in Coconut source)
    time = now + dt * ratio  #119 (line in Coconut source)
    left = _until(time, outputs)  #120 (line in Coconut source)
    return (left()[0][1], _coconut_partial(_synched, time, left))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_synched)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _until(time: float, outputs: Lazy) -> Lazy:  #124 (line in Coconut source)
    """The outputs from the last one that's before a time, or at it."""  #125 (line in Coconut source)
    while True:  #124 (line in Coconut source)
        rest = outputs()[1]  #126 (line in Coconut source)
        following = rest()  #127 (line in Coconut source)
        if following is not None and following[0][0] <= time:  #130 (line in Coconut source)
            try:  #129 (line in Coconut source)
                _coconut_tre_check_0 = _until is _coconut_recursive_func_0  #129 (line in Coconut source)
            except _coconut.NameError:  #129 (line in Coconut source)
                _coconut_tre_check_0 = False  #129 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #129 (line in Coconut source)
                (time, outputs,) = (time, rest,)  #129 (line in Coconut source)
                continue  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                return _coconut_tail_call_of(_until)(time, rest)  #129 (line in Coconut source)
        return outputs  #131 (line in Coconut source)
        return None  #124 (line in Coconut source)


_coconut_recursive_func_0 = _until  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #124 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def deltaEncode(dt: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> _Samples[_coconut_typevar_A_7]:  #135 (line in Coconut source)
    """
    deltaEncode :: Eq a => DTime -> [a] -> (a, [(DTime, Maybe a)])
    -- samples for embed, at regular times
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(deltaEncodeBy)((_coconut.operator.eq), dt, xs)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deltaEncode)  #135 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #143 (line in Coconut source)

def deltaEncodeBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_A_8], bool], dt: float, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> _Samples[_coconut_typevar_A_8]:  #143 (line in Coconut source)
    """
    deltaEncodeBy :: (a -> a -> Bool) -> DTime -> [a] -> (a, [(DTime, Maybe a)])
    """  #146 (line in Coconut source)
    inputs = reiterable(xs)  #147 (line in Coconut source)
    _coconut_case_match_to_0 = inputs  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_match_set_name_first = _coconut.unmatched  #149 (line in Coconut source)
        _coconut_match_set_name_later = _coconut.unmatched  #149 (line in Coconut source)
        first = _coconut.unmatched  #149 (line in Coconut source)
        later = _coconut.unmatched  #149 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_case_match_to_0)  #149 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_temp_0, 1))  #149 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) >= 1:  #149 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_1[0]  #149 (line in Coconut source)
            _coconut_match_set_name_later = _coconut_match_temp_0  #149 (line in Coconut source)
            _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        first = _coconut_match_set_name_first  #149 (line in Coconut source)
        later = _coconut_match_set_name_later  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            assert inputs is not None  #149 (line in Coconut source)
        return (  #150 (line in Coconut source)
            first,  #151 (line in Coconut source)
            zip(  #152 (line in Coconut source)
                _repeat(dt),  #153 (line in Coconut source)
                map(lambda last, x: nothing if eq(last, x) else Just(x), inputs, later)))  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        raise ValueError("deltaEncodeBy: Empty input list.")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deltaEncodeBy)  #143 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #161 (line in Coconut source)
    class _coconut_data_fields_FutureSF(_coconut.typing.Tuple['Step'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #161 (line in Coconut source)
        __match_args__ = ('unsafeSF',)  #161 (line in Coconut source)
        def __new__(cls, unsafeSF: 'Step') -> 'FutureSF[_coconut.typing.Any, _coconut.typing.Any]':  #161 (line in Coconut source)
            raise _coconut.NotImplementedError()  #161 (line in Coconut source)
        @_coconut.property  #161 (line in Coconut source)
        def unsafeSF(self) -> 'Step':  #161 (line in Coconut source)
            raise _coconut.NotImplementedError()  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    class _coconut_data_fields_FutureSF(_coconut.NamedTuple("FutureSF", [("unsafeSF", 'Step')]), _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #161 (line in Coconut source)
        __slots__ = ()  #161 (line in Coconut source)
class FutureSF(_coconut_data_fields_FutureSF[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut.typing.Generic[_coconut_typevar_A_9, _coconut_typevar_B_6]):  #161 (line in Coconut source)
    """
    newtype FutureSF a b
    -- a signal function that has started
    """  #165 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('unsafeSF',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        unsafeSF: Step  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unsafeSF,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unsafeSF',))  #161 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #168 (line in Coconut source)

def evalAtZero(sf: AnySF[_coconut_typevar_A_10, _coconut_typevar_B_7], x: _coconut_typevar_A_10) -> (_coconut.typing.Tuple[_coconut_typevar_B_7, FutureSF[_coconut_typevar_A_10, _coconut_typevar_B_7]]):  #168 (line in Coconut source)
    """
    evalAtZero :: SF a b -> a -> (b, FutureSF a b)
    -- the first output, and the rest of it
    """  #172 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_step_0 = asSF(sf).sfTF(x)  #174 (line in Coconut source)


    return (_coconut_where_y_0, FutureSF(_coconut_where_step_0))  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAtZero)  #168 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #177 (line in Coconut source)

def evalAt(future: FutureSF[_coconut_typevar_A_11, _coconut_typevar_B_8], dt: float, x: _coconut_typevar_A_11) -> (_coconut.typing.Tuple[_coconut_typevar_B_8, FutureSF[_coconut_typevar_A_11, _coconut_typevar_B_8]]):  #177 (line in Coconut source)
    """
    evalAt :: FutureSF a b -> DTime -> a -> (b, FutureSF a b)
    -- the next output, that long after the last one
    """  #181 (line in Coconut source)
    _coconut_where_y_1, _coconut_where_step_1 = future.unsafeSF(dt, x)  #183 (line in Coconut source)


    return (_coconut_where_y_1, FutureSF(_coconut_where_step_1))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAt)  #177 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #186 (line in Coconut source)

def evalFuture(sf: AnySF[_coconut_typevar_A_12, _coconut_typevar_B_9], x: _coconut_typevar_A_12, dt: float) -> (_coconut.typing.Tuple[_coconut_typevar_B_9, SF[_coconut_typevar_A_12, _coconut_typevar_B_9]]):  #186 (line in Coconut source)
    """
    evalFuture :: SF a b -> a -> DTime -> (b, SF a b)
    -- the first output, and a signal function that goes on dt later
    """  #190 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_step_2 = asSF(sf).sfTF(x)  #192 (line in Coconut source)


    return (_coconut_where_y_2, frozen(_coconut_where_step_2, dt))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalFuture)  #186 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "reactimate",  #196 (line in Coconut source)
    "ReactHandle",  #197 (line in Coconut source)
    "reactInit",  #198 (line in Coconut source)
    "react",  #199 (line in Coconut source)
    "embed",  #200 (line in Coconut source)
    "embedSynch",  #201 (line in Coconut source)
    "deltaEncode",  #202 (line in Coconut source)
    "deltaEncodeBy",  #203 (line in Coconut source)
    "FutureSF",  #204 (line in Coconut source)
    "evalAtZero",  #205 (line in Coconut source)
    "evalAt",  #206 (line in Coconut source)
    "evalFuture"]  #207 (line in Coconut source)
