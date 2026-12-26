#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c0b288f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/FRP/Yampa/Hybrid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""FRP.Yampa.Hybrid: from events to values that are always there, and back."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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




from prelude import Maybe  #4 (line in Coconut source)
from prelude.Control.Category import andThen  #5 (line in Coconut source)
from prelude.FRP.Yampa.Delays import iPre  #6 (line in Coconut source)
from prelude.FRP.Yampa.Event import Event  #7 (line in Coconut source)
from prelude.FRP.Yampa.Event import event  #7 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #7 (line in Coconut source)
from prelude.FRP.Yampa.Event import maybeToEvent  #7 (line in Coconut source)
from prelude.FRP.Yampa.Event import noEvent  #7 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #8 (line in Coconut source)
from prelude.FRP.Yampa.Scan import sscan  #9 (line in Coconut source)
from prelude.FRP.Yampa.Scan import stateful  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)

@_coconut_tco  #16 (line in Coconut source)
def hold(x: _coconut_typevar_A_0) -> SF[MaybeEvent[_coconut_typevar_A_0], _coconut_typevar_A_0]:  #12 (line in Coconut source)
    """
    hold :: a -> SF (Event a) a
    -- what was in the last event, or x until there is one
    """  #16 (line in Coconut source)
    return _coconut_tail_call_of(accumHoldBy)(lambda _, new: new, x)  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hold)  #12 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def dHold(x: _coconut_typevar_A_1) -> SF[MaybeEvent[_coconut_typevar_A_1], _coconut_typevar_A_1]:  #20 (line in Coconut source)
    """
    dHold :: a -> SF (Event a) a
    -- hold, one sample later
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(hold(x), iPre(x))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dHold)  #20 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def trackAndHold(x: _coconut_typevar_A_2) -> SF[Maybe[_coconut_typevar_A_2], _coconut_typevar_A_2]:  #28 (line in Coconut source)
    """
    trackAndHold :: a -> SF (Maybe a) a
    -- the input while it's a Just, and the last one while it's Nothing
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(maybeToEvent, hold(x))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trackAndHold)  #28 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def dTrackAndHold(x: _coconut_typevar_A_3) -> SF[Maybe[_coconut_typevar_A_3], _coconut_typevar_A_3]:  #36 (line in Coconut source)
    """
    dTrackAndHold :: a -> SF (Maybe a) a
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(trackAndHold(x), iPre(x))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dTrackAndHold)  #36 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def accum(x: _coconut_typevar_A_4) -> SF[MaybeEvent[_coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4]], MaybeEvent[_coconut_typevar_A_4]]:  #43 (line in Coconut source)
    """
    accum :: a -> SF (Event (a -> a)) (Event a)
    -- each event changes a value, which is in the event that comes out
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(accumBy)((lambda value, change: change(value)), x)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #43 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def accumHold(x: _coconut_typevar_A_5) -> SF[MaybeEvent[_coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_A_5]], _coconut_typevar_A_5]:  #51 (line in Coconut source)
    """
    accumHold :: a -> SF (Event (a -> a)) a
    -- a value that each event changes
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(accumHoldBy)((lambda value, change: change(value)), x)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumHold)  #51 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def dAccumHold(x: _coconut_typevar_A_6) -> SF[MaybeEvent[_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]], _coconut_typevar_A_6]:  #59 (line in Coconut source)
    """
    dAccumHold :: a -> SF (Event (a -> a)) a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(accumHold(x), iPre(x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dAccumHold)  #59 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def accumBy(func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_7], _coconut_typevar_B_0], x: _coconut_typevar_B_0) -> SF[MaybeEvent[_coconut_typevar_A_7], MaybeEvent[_coconut_typevar_B_0]]:  #66 (line in Coconut source)
    """
    accumBy :: (b -> a -> b) -> b -> SF (Event a) (Event b)
    -- accum, with a function from the value and what's in the event
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(stateful)(  #71 (line in Coconut source)
        lambda value, e: (  #72 (line in Coconut source)
            new := func(value, e.x), Event(new)  #73 (line in Coconut source)
        ) if (isinstance)(e, Event) else (value, noEvent),  #74 (line in Coconut source)
        x)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumBy)  #66 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def accumHoldBy(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_8], _coconut_typevar_B_1], x: _coconut_typevar_B_1) -> SF[MaybeEvent[_coconut_typevar_A_8], _coconut_typevar_B_1]:  #79 (line in Coconut source)
    """
    accumHoldBy :: (b -> a -> b) -> b -> SF (Event a) b
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(sscan)(lambda value, e: event(value, lambda new: func(value, new), e), x)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumHoldBy)  #79 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def dAccumHoldBy(func: _coconut.typing.Callable[[_coconut_typevar_B_2, _coconut_typevar_A_9], _coconut_typevar_B_2], x: _coconut_typevar_B_2) -> SF[MaybeEvent[_coconut_typevar_A_9], _coconut_typevar_B_2]:  #86 (line in Coconut source)
    """
    dAccumHoldBy :: (b -> a -> b) -> b -> SF (Event a) b
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(accumHoldBy(func, x), iPre(x))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dAccumHoldBy)  #86 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def accumFilter(  #93 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_A_10], (_coconut.typing.Tuple[_coconut_typevar_C_0, Maybe[_coconut_typevar_B_3]])],  #94 (line in Coconut source)
    x:  #95 (line in Coconut source)
    _coconut_typevar_C_0) -> SF[MaybeEvent[_coconut_typevar_A_10], MaybeEvent[_coconut_typevar_B_3]]:  #96 (line in Coconut source)
    """
    accumFilter :: (c -> a -> (c, Maybe b)) -> c -> SF (Event a) (Event b)
    -- accumBy, that can also give no event
    """  #100 (line in Coconut source)

    def next_state(value: _coconut_typevar_C_0, e: MaybeEvent[_coconut_typevar_A_10]) -> (_coconut.typing.Tuple[_coconut_typevar_C_0, MaybeEvent[_coconut_typevar_B_3]]):  #102 (line in Coconut source)
        if not (isinstance)(e, Event):  #103 (line in Coconut source)
            return (value, noEvent)  #104 (line in Coconut source)
        new, result = func(value, e.x)  #105 (line in Coconut source)
        return (new, maybeToEvent(result))  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_state, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0, "MaybeEvent": lambda: MaybeEvent, "_coconut_typevar_A_10": lambda: _coconut_typevar_A_10, "_coconut": lambda: _coconut, "_coconut_typevar_B_3": lambda: _coconut_typevar_B_3})  #102 (line in Coconut source)


    return _coconut_tail_call_of(stateful)(next_state, x)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumFilter)  #93 (line in Coconut source)


__all__ = [  #111 (line in Coconut source)
    "hold",  #112 (line in Coconut source)
    "dHold",  #113 (line in Coconut source)
    "trackAndHold",  #114 (line in Coconut source)
    "dTrackAndHold",  #115 (line in Coconut source)
    "accum",  #116 (line in Coconut source)
    "accumHold",  #117 (line in Coconut source)
    "dAccumHold",  #118 (line in Coconut source)
    "accumBy",  #119 (line in Coconut source)
    "accumHoldBy",  #120 (line in Coconut source)
    "dAccumHoldBy",  #121 (line in Coconut source)
    "accumFilter"]  #122 (line in Coconut source)
