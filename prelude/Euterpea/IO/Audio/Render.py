#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59cc921b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Euterpea/IO/Audio/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.Audio.Render (the Euterpea package): music as sound, given a
signal function for each instrument's notes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import itertools as _itertools  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Euterpea.IO.Audio.Types import SigFun  #9 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import mix  #9 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import samplesUntil  #9 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import source  #9 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import MEvent  #10 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import perform1Dur  #10 (line in Coconut source)
from prelude.Euterpea.Music import AbsPitch  #11 (line in Coconut source)
from prelude.Euterpea.Music import Dur  #11 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #11 (line in Coconut source)
from prelude.Euterpea.Music import Music  #11 (line in Coconut source)
from prelude.Euterpea.Music import Volume  #11 (line in Coconut source)
from prelude.Euterpea.Music import toMusic1  #11 (line in Coconut source)


#: type Instr a = Dur -> AbsPitch -> Volume -> [Double] -> a
#: -- a note, by how many seconds it takes, its pitch, its volume, and its
#: --  parameters
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    Instr = _coconut.TypeAliasType("Instr", '_coconut.typing.Callable[[Dur, AbsPitch, Volume, _coconut.typing.Sequence[float]], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Instr = _coconut_type_alias('Instr', '_coconut.typing.Callable[[Dur, AbsPitch, Volume, _coconut.typing.Sequence[float]], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #17 (line in Coconut source)


#: type InstrMap a = [(InstrumentName, Instr a)]
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    InstrMap = _coconut.TypeAliasType("InstrMap", '_coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, Instr[_coconut_typevar_A_1]])]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    InstrMap = _coconut_type_alias('InstrMap', '_coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, Instr[_coconut_typevar_A_1]])]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #20 (line in Coconut source)



@_coconut_tco  #23 (line in Coconut source)
def _signal_of(  #23 (line in Coconut source)
    instruments: T.Mapping[InstrumentName, Instr[SigFun[T.Any, T.Any]]],  #24 (line in Coconut source)
    event: MEvent  #25 (line in Coconut source)
    ) -> SigFun[T.Any, T.Any]:  #26 (line in Coconut source)
    if event.eInst not in instruments:  #27 (line in Coconut source)
        raise ValueError(  #28 (line in Coconut source)
            f"Instrument {event.eInst.name} does not have a matching Instr in the supplied InstrMap.")  #29 (line in Coconut source)
    return _coconut_tail_call_of(instruments[event.eInst])(event.eDur, event.ePitch, event.eVol, event.eParams)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal_of)  #23 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _rendered(events: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, T.Iterator[T.Any]])]) -> _coconut.typing.Iterable[T.Any]:  #34 (line in Coconut source)
    """All of the samples, from when each note starts and ends, in samples, and its own."""  #35 (line in Coconut source)
    # the notes that are playing only change where one starts or ends
    changes = sorted({0, *(at for start, end, _ in events for at in (start, end))})  #37 (line in Coconut source)
    starting = collectby(  #38 (line in Coconut source)
        _coconut.operator.itemgetter((0)),  #39 (line in Coconut source)
        [(start, i) for i, (start, end, _) in enumerate(events) if end > start], _coconut.operator.itemgetter((1)))  #40 (line in Coconut source)
    ending = collectby(  #43 (line in Coconut source)
        _coconut.operator.itemgetter((0)), [(end, i) for i, (start, end, _) in enumerate(events) if end > start], _coconut.operator.itemgetter((1)))  #44 (line in Coconut source)
    playing: _coconut.typing.Iterable[T.Any] = _coconut_iter_getitem(scan(  #46 (line in Coconut source)
        lambda now, at: now - frozenset(ending.get(at, ())) | frozenset(  #47 (line in Coconut source)
            starting.get(at, ())),  #48 (line in Coconut source)
        changes,  #50 (line in Coconut source)
        frozenset()), _coconut.slice(1, None))  #51 (line in Coconut source)

    @_coconut_tco  #54 (line in Coconut source)
    def between(start: int, end: int, now: frozenset[int]) -> _coconut.typing.Iterable[T.Any]:  #54 (line in Coconut source)
        notes = [events[i][2] for i in sorted(now)]  #55 (line in Coconut source)
        sounds: _coconut.typing.Iterable[T.Any] = (  #56 (line in Coconut source)
            (reduce(mix, together) for together in zip(*notes))  #57 (line in Coconut source)
            if notes  #58 (line in Coconut source)
            else _itertools.repeat(0.0))  #59 (line in Coconut source)
        return _coconut_tail_call_of(_itertools.islice)(sounds, end - start)  #61 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(between, None, lambda: {"int": lambda: int, "frozenset": lambda: frozenset, "_coconut": lambda: _coconut, "T": lambda: T})  #54 (line in Coconut source)


    parts = (  #63 (line in Coconut source)
        between(start, end, now)  #64 (line in Coconut source)
        for start, end, now in zip(changes, changes[1:], playing))  #65 (line in Coconut source)
    return _coconut_tail_call_of(_itertools.chain)(flatten(parts), _itertools.repeat(0.0))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #34 (line in Coconut source)


def renderSF(  #70 (line in Coconut source)
    music: Music[T.Any],  #71 (line in Coconut source)
    instruments: InstrMap[SigFun[T.Any, T.Any]]) -> (  #72 (line in Coconut source)
    _coconut.typing.Tuple[float, SigFun[T.Any, T.Any]]):  #73 (line in Coconut source)
    """
    renderSF :: (Clock p, ToMusic1 a, AudioSample b) => Music a -> InstrMap (Signal p () b) -> (Double, Signal p () b)
    -- how many seconds the music takes, and its sound
    """  #77 (line in Coconut source)
    events, d = perform1Dur(toMusic1(music))  #78 (line in Coconut source)
    by_name = dict(reversed(instruments))  #79 (line in Coconut source)
    signals = [(event, _signal_of(by_name, event)) for event in events]  #80 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def played(rate: float) -> _coconut.typing.Iterable[T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_rendered)([(  #83 (line in Coconut source)
                samplesUntil(event.eTime, rate),  #85 (line in Coconut source)
                samplesUntil(event.eTime + event.eDur, rate),  #86 (line in Coconut source)
                sf.run(rate, _itertools.repeat(())))  #87 (line in Coconut source)
            for event, sf in signals])  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(played, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #82 (line in Coconut source)


    return (float(d), source(played))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSF)  #70 (line in Coconut source)


__all__ = [  #95 (line in Coconut source)
    "Instr",  #96 (line in Coconut source)
    "InstrMap",  #97 (line in Coconut source)
    "renderSF"]  #98 (line in Coconut source)
