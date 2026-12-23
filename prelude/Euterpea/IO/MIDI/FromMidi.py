#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x468882d5

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Euterpea/IO/MIDI/FromMidi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.MIDI.FromMidi (the Euterpea package, with FromMidi2): music
from MIDI files.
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.num import Rational  #9 (line in Coconut source)
from prelude.Codec.Midi import Message  #10 (line in Coconut source)
from prelude.Codec.Midi import Midi  #10 (line in Coconut source)
from prelude.Codec.Midi import MultiTrack  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOff  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #10 (line in Coconut source)
from prelude.Codec.Midi import ProgramChange  #10 (line in Coconut source)
from prelude.Codec.Midi import TempoChange  #10 (line in Coconut source)
from prelude.Codec.Midi import Ticks  #10 (line in Coconut source)
from prelude.Codec.Midi import TicksPerBeat  #10 (line in Coconut source)
from prelude.Codec.Midi import TimeDiv  #10 (line in Coconut source)
from prelude.Codec.Midi import Track  #10 (line in Coconut source)
from prelude.Codec.Midi import toAbsTime  #10 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.GeneralMidi import fromGM  #24 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import MEvent  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import Performance  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import perform  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.ToMidi import _PERCUSSION  #26 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.ToMidi import splitByInst  #26 (line in Coconut source)
from prelude.Euterpea.Music import AbsPitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import Dur  #27 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #27 (line in Coconut source)
from prelude.Euterpea.Music import Music  #27 (line in Coconut source)
from prelude.Euterpea.Music import Music1  #27 (line in Coconut source)
from prelude.Euterpea.Music import OfVolume  #27 (line in Coconut source)
from prelude.Euterpea.Music import Percussion  #27 (line in Coconut source)
from prelude.Euterpea.Music import Pitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import Volume  #27 (line in Coconut source)
from prelude.Euterpea.Music import chord  #27 (line in Coconut source)
from prelude.Euterpea.Music import instrument  #27 (line in Coconut source)
from prelude.Euterpea.Music import line  #27 (line in Coconut source)
from prelude.Euterpea.Music import note  #27 (line in Coconut source)
from prelude.Euterpea.Music import offset  #27 (line in Coconut source)
from prelude.Euterpea.Music import pitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import removeZeros  #27 (line in Coconut source)
from prelude.Euterpea.Music import rest  #27 (line in Coconut source)
from prelude.Euterpea.Music import tempo  #27 (line in Coconut source)


class _Played(_coconut.typing.NamedTuple("_Played", [("start", 'Dur'), ("d", 'Dur'), ("key", 'AbsPitch'), ("volume", 'Volume')])):  #49 (line in Coconut source)
    """A note of a track, with times in whole notes."""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('start', 'd', 'key', 'volume')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        start: Dur  #49 (line in Coconut source)
        d: Dur  #49 (line in Coconut source)
        key: AbsPitch  #49 (line in Coconut source)
        volume: Volume  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, d, key, volume,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'd', 'key', 'volume'))  #49 (line in Coconut source)

class _NewTempo(_coconut.typing.NamedTuple("_NewTempo", [("start", 'Dur'), ("tempo", 'int')])):  #53 (line in Coconut source)
    """Where the microseconds per beat change."""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('start', 'tempo')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        start: Dur  #53 (line in Coconut source)
        tempo: int  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, tempo,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'tempo'))  #53 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _whole_notes(division: TimeDiv, ticks: Ticks) -> Rational:  #57 (line in Coconut source)
        """How many whole notes some ticks are."""  #57 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 division, ticks', {"division": 'TimeDiv', "ticks": 'Ticks', "return": 'Rational'})  #58 (line in Coconut source)
    def _whole_notes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """How many whole notes some ticks are."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #57 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_per_beat = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_ticks = _coconut_sentinel  #60 (line in Coconut source)
                per_beat = _coconut_sentinel  #60 (line in Coconut source)
                ticks = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ticks" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ticks")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TicksPerBeat):  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, TicksPerBeat, 'TicksPerBeat', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    _coconut_match_set_name_ticks = _coconut_match_temp_1  #60 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_per_beat = _coconut_match_temp_2[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                per_beat = _coconut_match_set_name_per_beat  #60 (line in Coconut source)
                ticks = _coconut_match_set_name_ticks  #60 (line in Coconut source)

                return _coconut_tail_call_of(Rational)(ticks, per_beat * 4)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #61 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #61 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_division = _coconut_sentinel  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_ticks = _coconut_sentinel  # type: ignore  #61 (line in Coconut source)
                division = _coconut_sentinel  # type: ignore  #61 (line in Coconut source)
                ticks = _coconut_sentinel  # type: ignore  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("division" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ticks" in _coconut_match_kwargs)):  # type: ignore  #61 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("division")  # type: ignore  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ticks")  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_division = _coconut_match_temp_3  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_ticks = _coconut_match_temp_4  # type: ignore  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #61 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #61 (line in Coconut source)
                division = _coconut_match_set_name_division  # type: ignore  #61 (line in Coconut source)
                ticks = _coconut_match_set_name_ticks  # type: ignore  #61 (line in Coconut source)

                return _coconut_tail_call_of(Rational)(ticks, division.frames * division.ticks)  # type: ignore  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _whole_notes:', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




def _is_off(message: Message) -> bool:  #64 (line in Coconut source)
    """Whether a message ends a note (one that starts it silently does too)."""  #65 (line in Coconut source)
    return (isinstance)(message, NoteOff) or ((isinstance)(message, NoteOn) and message.velocity == 0)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_off)  #64 (line in Coconut source)


def _ends(track: Track[Ticks]) -> T.Dict[(_coconut.typing.Tuple[int, AbsPitch]), T.List[(_coconut.typing.Tuple[Ticks, int])]]:  #69 (line in Coconut source)
    """When each channel's notes of each pitch end, and which message that is."""  #70 (line in Coconut source)
    return collectby(_coconut.operator.itemgetter((0)), [((m.channel, m.key), (when, i)) for i, (when, m) in enumerate(track) if _is_off(m)], _coconut.operator.itemgetter((1)))  # type: ignore  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #69 (line in Coconut source)


def _programs(track: Track[Ticks]) -> _coconut.typing.Iterable[frozendict[int, int]]:  #78 (line in Coconut source)
    """What instrument each channel has before each message."""  #79 (line in Coconut source)
    return scan(  #80 (line in Coconut source)
        lambda known, timed: (  #81 (line in Coconut source)
            known | frozendict({timed[1].channel: timed[1].preset}) if (isinstance)(timed[1], ProgramChange) else known),  #82 (line in Coconut source)
        track,  #84 (line in Coconut source)
        frozendict())  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_programs)  #78 (line in Coconut source)


def _notes(division: TimeDiv, track: Track[Ticks]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, _Played])]:  #89 (line in Coconut source)
    """A track's notes, by when they start. One that nothing ends lasts as long as the track."""  #90 (line in Coconut source)
    ends = _ends(track)  #91 (line in Coconut source)
    last = max(map(_coconut.operator.itemgetter((0)), track), default=0)  #92 (line in Coconut source)

    def played(i: int, when: Ticks, m: NoteOn, programs: frozendict[int, int]) -> (_coconut.typing.Tuple[InstrumentName, _Played]):  #94 (line in Coconut source)
        end = next(iter((at for at, j in ends.get((m.channel, m.key), []) if j > i)), last)  #95 (line in Coconut source)
        name = Percussion if m.channel == _PERCUSSION else fromGM(programs.get(m.channel, 0))  #96 (line in Coconut source)
        start = _whole_notes(division, when)  #97 (line in Coconut source)
        return (name, _Played(start, _whole_notes(division, end) - start, m.key, m.velocity))  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(played, None, lambda: {"int": lambda: int, "Ticks": lambda: Ticks, "NoteOn": lambda: NoteOn, "frozendict": lambda: frozendict, "_coconut": lambda: _coconut, "InstrumentName": lambda: InstrumentName, "_Played": lambda: _Played})  #94 (line in Coconut source)


    return [  #100 (line in Coconut source)
        played(i, when, m, programs)  #101 (line in Coconut source)
        for i, ((when, m), programs) in enumerate(zip(track, _programs(track)))  #102 (line in Coconut source)
        if (isinstance)(m, NoteOn) and m.velocity > 0]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #89 (line in Coconut source)


def _tempos(division: TimeDiv, tracks: _coconut.typing.Sequence[Track[Ticks]]) -> _coconut.typing.Sequence[_NewTempo]:  #107 (line in Coconut source)
    return sorted([  #108 (line in Coconut source)
            _NewTempo(_whole_notes(division, when), m.tempo)  #110 (line in Coconut source)
            for track in tracks  #111 (line in Coconut source)
            for when, m in track  #112 (line in Coconut source)
            if (isinstance)(m, TempoChange)],  #113 (line in Coconut source)
        key=((lambda _coconut_obj: _coconut_obj.start) if TYPE_CHECKING else _coconut.operator.attrgetter("start")))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tempos)  #107 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def _offset(d: Dur, music: Music[_coconut_typevar_A_0]) -> Music[_coconut_typevar_A_0]:  #119 (line in Coconut source)
    if d:  #119 (line in Coconut source)
        return _coconut_tail_call_of(offset)(d, music)  #119 (line in Coconut source)
    return music  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #119 (line in Coconut source)


def _to_music(notes: _coconut.typing.Sequence[_Played], tempos: _coconut.typing.Sequence[_NewTempo]) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #122 (line in Coconut source)
    """Notes, with what's after each change of tempo inside of it."""  #123 (line in Coconut source)
    changes = [_NewTempo(0, 500000), *(new for new in tempos if new.start <= max(map(((lambda _coconut_obj: _coconut_obj.start) if TYPE_CHECKING else _coconut.operator.attrgetter("start")), notes), default=0))]  #124 (line in Coconut source)
    ends = [*map(((lambda _coconut_obj: _coconut_obj.start) if TYPE_CHECKING else _coconut.operator.attrgetter("start")), changes[1:]), _math.inf]  #125 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def within(after: Music[T.Any], where: (_coconut.typing.Tuple[_NewTempo, _NewTempo, Dur])) -> Music[T.Any]:  #127 (line in Coconut source)
        before, new, end = where  #128 (line in Coconut source)
        here = [  #129 (line in Coconut source)
            _offset(played.start - new.start, note(played.d, (pitch(played.key), played.volume)))  #130 (line in Coconut source)
            for played in notes if new.start <= played.start < end]  #131 (line in Coconut source)
        inside = chord([*here, *([] if end == _math.inf else [_offset(end - new.start, after),])])  #133 (line in Coconut source)
        if before.tempo != new.tempo:  #134 (line in Coconut source)
            return _coconut_tail_call_of(tempo)(Rational(before.tempo, new.tempo), inside)  #134 (line in Coconut source)
        return inside  #134 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within, None, lambda: {"Music": lambda: Music, "T": lambda: T, "_coconut": lambda: _coconut, "_NewTempo": lambda: _NewTempo, "Dur": lambda: Dur})  #127 (line in Coconut source)


    return reduce(within, reversed([*zip([changes[0], *changes], changes, ends),]), rest(0))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_music)  #122 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def fromMidi(midi: Midi) -> Music1:  #139 (line in Coconut source)
    """
    fromMidi :: Midi -> Music1
    -- with each track's notes of each instrument at once. (In a file with
    --  more than one track, all of them follow the tempos that any has)
    """  #144 (line in Coconut source)
    tracks = list(map(toAbsTime, midi.tracks))  #145 (line in Coconut source)
    division = midi.timeDiv  #146 (line in Coconut source)
    together = (isinstance)(midi.fileType, MultiTrack)  #147 (line in Coconut source)

    def of_track(track: Track[Ticks]) -> _coconut.typing.Sequence[Music[T.Any]]:  #149 (line in Coconut source)
        tempos = _tempos(division, tracks if together else [track,])  #150 (line in Coconut source)
        by_instrument = collectby(_coconut.operator.itemgetter((0)), _notes(division, track), _coconut.operator.itemgetter((1)))  #151 (line in Coconut source)
        return [instrument(name, _to_music(notes, tempos)) for name, notes in by_instrument.items()]  #152 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_track, None, lambda: {"Track": lambda: Track, "Ticks": lambda: Ticks, "_coconut": lambda: _coconut, "Music": lambda: Music, "T": lambda: T})  #149 (line in Coconut source)


    found = [music for track in tracks for music in of_track(track)]  #154 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((p, (OfVolume(v),))) for [p, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #155 (line in Coconut source)
    else:  #155 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #155 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
            _coconut_match_check_1 = False  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #155 (line in Coconut source)
                p = _coconut_sentinel  #155 (line in Coconut source)
                v = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #155 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #155 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_5[0]  #155 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_5[1]  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                p = _coconut_match_set_name_p  #155 (line in Coconut source)
                v = _coconut_match_set_name_v  #155 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #155 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return chord(found).__fmap__((def ((p, v)) => (p, (OfVolume(v),))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
            if _coconut_match_check_1 is False:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('return chord(found).__fmap__((def ((p, v)) => (p, (OfVolume(v),))))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
            return (p, (OfVolume(v),))  #155 (line in Coconut source)

    return _coconut_tail_call_of(chord(found).__fmap__)((((lambda _coconut_lambda_arg_0: ([((p, (OfVolume(v),))) for [p, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #155 (line in Coconut source)


# Finding melodies and chords:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMidi)  #139 (line in Coconut source)


class _coconut_union_Chunk(_coconut.union_base):  #161 (line in Coconut source)
    """
    data Chunk = Par [Chunk] | Seq [Chunk] | Chord [Chunk] | E MEvent | R Onset Dur
    -- notes, put together by when they are
    """  #165 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChunkPar], _coconut.typing.Type[ChunkSeq], _coconut.typing.Type[ChunkChord], _coconut.typing.Type[ChunkEvent], _coconut.typing.Type[ChunkRest]], ...]]'  #161 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Chunk]]'  #161 (line in Coconut source)
    else:  #161 (line in Coconut source)
        _coconut_union_variants = ('ChunkPar', 'ChunkSeq', 'ChunkChord', 'ChunkEvent', 'ChunkRest')  #161 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Chunk'))(_coconut_union_Chunk)  #161 (line in Coconut source)
class ChunkPar(_coconut_union_Chunk, _coconut.typing.NamedTuple("ChunkPar", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('chunks',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #166 (line in Coconut source)
class ChunkSeq(_coconut_union_Chunk, _coconut.typing.NamedTuple("ChunkSeq", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('chunks',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #167 (line in Coconut source)
class ChunkChord(_coconut_union_Chunk, _coconut.typing.NamedTuple("ChunkChord", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('chunks',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #168 (line in Coconut source)
class ChunkEvent(_coconut_union_Chunk, _coconut.typing.NamedTuple("ChunkEvent", [("event", 'MEvent')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('event',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        event: MEvent  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event',))  #169 (line in Coconut source)
class ChunkRest(_coconut_union_Chunk, _coconut.typing.NamedTuple("ChunkRest", [("onset", 'Dur'), ("d", 'Dur')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('onset', 'd')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        onset: Dur  #170 (line in Coconut source)
        d: Dur  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (onset, d,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('onset', 'd'))  #170 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    Chunk = ChunkPar | ChunkSeq | ChunkChord | ChunkEvent | ChunkRest  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _coconut_union_Chunk.__union_variants__ = (ChunkPar, ChunkSeq, ChunkChord, ChunkEvent, ChunkRest)  #161 (line in Coconut source)
    _coconut_union_Chunk.__union__ = _coconut_union_Chunk  #161 (line in Coconut source)
    Chunk = _coconut_union_Chunk  #161 (line in Coconut source)

if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def chunkOnset(chunk: Chunk) -> Dur:  #173 (line in Coconut source)
        """
    chunkOnset :: Chunk -> Onset
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(chunk: Chunk) -> None:  #173 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkPar) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest):  #173 (line in Coconut source)
            pass  #173 (line in Coconut source)
        else:  #173 (line in Coconut source)
            _coconut.match_must_be_total(chunk)  #173 (line in Coconut source)

else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'Dur'})  #176 (line in Coconut source)
    def chunkOnset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    chunkOnset :: Chunk -> Onset
    """  #173 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #173 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #173 (line in Coconut source)
        while True:  #173 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #173 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #173 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
            if not _coconut_match_check_2:  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #178 (line in Coconut source)
                    chunks = _coconut_sentinel  #178 (line in Coconut source)
                if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ChunkPar):  #178 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ChunkPar and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ChunkPar, 'ChunkPar', 1)  #178 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #178 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_7[0]  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_2 = True  #178 (line in Coconut source)
                if _coconut_match_check_2:  #178 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #178 (line in Coconut source)

                    return min(map(chunkOnset, chunks), default=0)  #178 (line in Coconut source)

            if not _coconut_match_check_2:  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #179 (line in Coconut source)
                    chunks = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ChunkSeq):  #179 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ChunkSeq and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ChunkSeq, 'ChunkSeq', 1)  #179 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_9[0]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_2 = True  #179 (line in Coconut source)
                if _coconut_match_check_2:  #179 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #179 (line in Coconut source)

                    try:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = chunkOnset is _coconut_recursive_func_0  #179 (line in Coconut source)
                    except _coconut.NameError:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = False  #179 (line in Coconut source)
                    if _coconut_tre_check_0:  #179 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(chunks[0])  #179 (line in Coconut source)
                        continue  #179 (line in Coconut source)
                    else:  #179 (line in Coconut source)
                        return _coconut_tail_call_of(chunkOnset)(chunks[0])  #179 (line in Coconut source)


            if not _coconut_match_check_2:  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #180 (line in Coconut source)
                    chunks = _coconut_sentinel  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ChunkChord):  #180 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ChunkChord and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ChunkChord, 'ChunkChord', 1)  #180 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_11[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_2 = True  #180 (line in Coconut source)
                if _coconut_match_check_2:  #180 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #180 (line in Coconut source)

                    try:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = chunkOnset is _coconut_recursive_func_0  #180 (line in Coconut source)
                    except _coconut.NameError:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = False  #180 (line in Coconut source)
                    if _coconut_tre_check_0:  #180 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(chunks[0])  #180 (line in Coconut source)
                        continue  #180 (line in Coconut source)
                    else:  #180 (line in Coconut source)
                        return _coconut_tail_call_of(chunkOnset)(chunks[0])  #180 (line in Coconut source)


            if not _coconut_match_check_2:  #181 (line in Coconut source)
                if TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_sentinel  #181 (line in Coconut source)
                    event = _coconut_sentinel  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, ChunkEvent):  #181 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ChunkEvent and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ChunkEvent, 'ChunkEvent', 1)  #181 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_event = _coconut_match_temp_13[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_2 = True  #181 (line in Coconut source)
                if _coconut_match_check_2:  #181 (line in Coconut source)
                    event = _coconut_match_set_name_event  #181 (line in Coconut source)

                    return event.eTime  #181 (line in Coconut source)

            if not _coconut_match_check_2:  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                    _coconut_match_set_name_onset = _coconut_sentinel  #182 (line in Coconut source)
                    onset = _coconut_sentinel  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ChunkRest):  #182 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ChunkRest and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, ChunkRest, 'ChunkRest', 2)  #182 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_onset = _coconut_match_temp_15[0]  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_2 = True  #182 (line in Coconut source)
                if _coconut_match_check_2:  #182 (line in Coconut source)
                    onset = _coconut_match_set_name_onset  #182 (line in Coconut source)

                    return onset  #182 (line in Coconut source)



            if _coconut_match_check_2 is False:  #173 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def chunkOnset:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)
            return None  #173 (line in Coconut source)

    _coconut_recursive_func_0 = chunkOnset  #173 (line in Coconut source)



def chunkEnd(chunk: Chunk) -> Dur:  #185 (line in Coconut source)
    """
    chunkEnd :: Chunk -> Onset
    """  #188 (line in Coconut source)
    return chunkOnset(chunk) + chunkDur(chunk)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkEnd)  #185 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def chunkDur(chunk: Chunk) -> Dur:  #192 (line in Coconut source)
        """
    chunkDur :: Chunk -> Dur
    """  #192 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #192 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(chunk: Chunk) -> None:  #192 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkPar) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest):  #192 (line in Coconut source)
            pass  #192 (line in Coconut source)
        else:  #192 (line in Coconut source)
            _coconut.match_must_be_total(chunk)  #192 (line in Coconut source)

else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('0 chunk', {"chunk": 'Chunk', "return": 'Dur'})  #195 (line in Coconut source)
    def chunkDur(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        """
    chunkDur :: Chunk -> Dur
    """  #192 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #192 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #192 (line in Coconut source)
        while True:  #192 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #192 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #192 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #192 (line in Coconut source)
            if not _coconut_match_check_3:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_sentinel  #197 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #197 (line in Coconut source)
                    chunk = _coconut_sentinel  #197 (line in Coconut source)
                    chunks = _coconut_sentinel  #197 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #197 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ChunkPar):  #197 (line in Coconut source)
                        _coconut_match_set_name_chunk = _coconut_match_temp_16  #197 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ChunkPar and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ChunkPar, 'ChunkPar', 1)  #197 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #197 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_17[0]  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_3 = True  #197 (line in Coconut source)
                if _coconut_match_check_3:  #197 (line in Coconut source)
                    chunk = _coconut_match_set_name_chunk  #197 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #197 (line in Coconut source)

                    return max(map(chunkEnd, chunks), default=0) - chunkOnset(chunk)  #197 (line in Coconut source)

            if not _coconut_match_check_3:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #198 (line in Coconut source)
                    chunks = _coconut_sentinel  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, ChunkSeq):  #198 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ChunkSeq and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, ChunkSeq, 'ChunkSeq', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_19[0]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_3 = True  #198 (line in Coconut source)
                if _coconut_match_check_3:  #198 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #198 (line in Coconut source)

                    return sum(map(chunkDur, chunks))  #198 (line in Coconut source)

            if not _coconut_match_check_3:  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_sentinel  #199 (line in Coconut source)
                    chunks = _coconut_sentinel  #199 (line in Coconut source)
                if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #199 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, ChunkChord):  #199 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ChunkChord and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, ChunkChord, 'ChunkChord', 1)  #199 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #199 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_21[0]  #199 (line in Coconut source)
                            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                _coconut_match_check_3 = True  #199 (line in Coconut source)
                if _coconut_match_check_3:  #199 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #199 (line in Coconut source)

                    try:  #199 (line in Coconut source)
                        _coconut_tre_check_0 = chunkDur is _coconut_recursive_func_1  #199 (line in Coconut source)
                    except _coconut.NameError:  #199 (line in Coconut source)
                        _coconut_tre_check_0 = False  #199 (line in Coconut source)
                    if _coconut_tre_check_0:  #199 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(chunks[0])  #199 (line in Coconut source)
                        continue  #199 (line in Coconut source)
                    else:  #199 (line in Coconut source)
                        return _coconut_tail_call_of(chunkDur)(chunks[0])  #199 (line in Coconut source)


            if not _coconut_match_check_3:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_sentinel  #200 (line in Coconut source)
                    event = _coconut_sentinel  #200 (line in Coconut source)
                if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, ChunkEvent):  #200 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ChunkEvent and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ChunkEvent, 'ChunkEvent', 1)  #200 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #200 (line in Coconut source)
                            _coconut_match_set_name_event = _coconut_match_temp_23[0]  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_3 = True  #200 (line in Coconut source)
                if _coconut_match_check_3:  #200 (line in Coconut source)
                    event = _coconut_match_set_name_event  #200 (line in Coconut source)

                    return event.eDur  #200 (line in Coconut source)

            if not _coconut_match_check_3:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #201 (line in Coconut source)
                    d = _coconut_sentinel  #201 (line in Coconut source)
                if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, ChunkRest):  #201 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ChunkRest and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, ChunkRest, 'ChunkRest', 2)  #201 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_25[1]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_3 = True  #201 (line in Coconut source)
                if _coconut_match_check_3:  #201 (line in Coconut source)
                    d = _coconut_match_set_name_d  #201 (line in Coconut source)

                    return d  #201 (line in Coconut source)



            if _coconut_match_check_3 is False:  #192 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def chunkDur:', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)
            return None  #192 (line in Coconut source)

    _coconut_recursive_func_1 = chunkDur  #192 (line in Coconut source)



def _chunk_chords(chunks: _coconut.typing.Sequence[Chunk]) -> _coconut.typing.Sequence[Chunk]:  #204 (line in Coconut source)
    """With what starts and ends at the same times as chords."""  #205 (line in Coconut source)
    return [  #206 (line in Coconut source)
        ChunkChord(together) if len(together) > 1 else together[0]  #207 (line in Coconut source)
        for together in collectby(lift(_coconut_comma_op)(chunkOnset, chunkDur), chunks).values()]  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk_chords)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _voices(follows: _coconut.typing.Callable[[Dur, Dur], bool], chunks: _coconut.typing.Sequence[Chunk], found: _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]=()) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]:  #212 (line in Coconut source)
    """
    Chunks, in the order that they start, as sequences: each has the first
    that's left, and then whatever can follow what it already has.
    """  #216 (line in Coconut source)
    if not chunks:  #217 (line in Coconut source)
        return found  #218 (line in Coconut source)
    ends: T.List[Dur] = [*scan(  #219 (line in Coconut source)
        lambda end, chunk: chunkEnd(chunk) if follows(end, chunkOnset(chunk)) else end, chunks, chunkOnset(chunks[0])),]  #220 (line in Coconut source)
    taken = [follows(end, chunkOnset(chunk)) for end, chunk in zip(ends, chunks)]  #222 (line in Coconut source)
    voice = [chunk for chunk, is_in in zip(chunks, taken) if is_in]  #223 (line in Coconut source)
    others = [chunk for chunk, is_in in zip(chunks, taken) if not is_in]  #224 (line in Coconut source)
    return _coconut_tail_call_of(_voices)(follows, others, (*found, voice))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_voices)  #212 (line in Coconut source)


def _with_rests(chunks: _coconut.typing.Sequence[Chunk]) -> _coconut.typing.Sequence[Chunk]:  #228 (line in Coconut source)
    """A sequence with the rests between what's in it."""  #229 (line in Coconut source)
    return [  #230 (line in Coconut source)
        chunk  #231 (line in Coconut source)
        for before, after in zip([None, *chunks], chunks)  #232 (line in Coconut source)
        for chunk in (  #233 (line in Coconut source)
            [after,] if before is None or chunkEnd(before) == chunkOnset(after)  #234 (line in Coconut source)
            else [ChunkRest(chunkEnd(before), chunkOnset(after) - chunkEnd(before)), after])]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_rests)  #228 (line in Coconut source)


def _joined(voices: _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]) -> _coconut.typing.Sequence[Chunk]:  #240 (line in Coconut source)
    return [ChunkSeq(voice) if len(voice) > 1 else voice[0] for voice in voices]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #240 (line in Coconut source)


def chunkEvents(events: Performance) -> Chunk:  #243 (line in Coconut source)
    """
    chunkEvents :: [MEvent] -> Chunk
    -- chords, then melodies of notes that follow each other, and then those
    --  with rests between them
    """  #248 (line in Coconut source)
    return (  #249 (line in Coconut source)
        (ChunkPar)(  #260 (line in Coconut source)
        (_joined)(  #259 (line in Coconut source)
        (list)(  #258 (line in Coconut source)
        (map)(_with_rests,  #257 (line in Coconut source)
        (_voices)((_coconut.operator.le),  #256 (line in Coconut source)
        (_joined)(  #255 (line in Coconut source)
        (_voices)((_coconut.operator.eq),  #254 (line in Coconut source)
        (_chunk_chords)(  #253 (line in Coconut source)
        (list)(  #252 (line in Coconut source)
        (map)(ChunkEvent,  #251 (line in Coconut source)
        (sorted)(events, key=lift(_coconut_comma_op)(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((lambda _coconut_obj: _coconut_obj.ePitch) if TYPE_CHECKING else _coconut.operator.attrgetter("ePitch")))))))))))))))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkEvents)  #243 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def chunkToMusic(chunk: Chunk) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #263 (line in Coconut source)
        """
    chunkToMusic :: Chunk -> Music (Pitch, Volume)
    """  #263 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #263 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(chunk: Chunk) -> None:  #263 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkPar):  #263 (line in Coconut source)
            pass  #263 (line in Coconut source)
        else:  #263 (line in Coconut source)
            _coconut.match_must_be_total(chunk)  #263 (line in Coconut source)

else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'Music[(_coconut.typing.Tuple[Pitch, Volume])]'})  #266 (line in Coconut source)
    def chunkToMusic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
        """
    chunkToMusic :: Chunk -> Music (Pitch, Volume)
    """  #263 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        if TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #263 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #269 (line in Coconut source)
                event = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ChunkEvent):  #269 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ChunkEvent and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ChunkEvent, 'ChunkEvent', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_27[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                event = _coconut_match_set_name_event  #269 (line in Coconut source)

                return _coconut_tail_call_of(note)(event.eDur / 2, (pitch(event.ePitch), event.eVol))  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #270 (line in Coconut source)
                d = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, ChunkRest):  #270 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is ChunkRest and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, ChunkRest, 'ChunkRest', 2)  #270 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_29[1]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                d = _coconut_match_set_name_d  #270 (line in Coconut source)

                return _coconut_tail_call_of(rest)(Rational(d) / 2)  #270 (line in Coconut source)

        if not _coconut_match_check_4:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #271 (line in Coconut source)
                chunks = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ChunkSeq):  #271 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ChunkSeq and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, ChunkSeq, 'ChunkSeq', 1)  #271 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_31[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_4 = True  #271 (line in Coconut source)
            if _coconut_match_check_4:  #271 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #271 (line in Coconut source)

                return _coconut_tail_call_of(line)(map(chunkToMusic, chunks))  #271 (line in Coconut source)

        if not _coconut_match_check_4:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #272 (line in Coconut source)
                chunks = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ChunkChord):  #272 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is ChunkChord and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, ChunkChord, 'ChunkChord', 1)  #272 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_33[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_4 = True  #272 (line in Coconut source)
            if _coconut_match_check_4:  #272 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #272 (line in Coconut source)

                return _coconut_tail_call_of(chord)(map(chunkToMusic, chunks))  #272 (line in Coconut source)

        if not _coconut_match_check_4:  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #273 (line in Coconut source)
                chunks = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, ChunkPar):  #273 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is ChunkPar and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, ChunkPar, 'ChunkPar', 1)  #273 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_35[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_4 = True  #273 (line in Coconut source)
            if _coconut_match_check_4:  #273 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #273 (line in Coconut source)

                return _coconut_tail_call_of(chord)((offset(Rational(chunkOnset(c)) / 2, chunkToMusic(c)) for c in chunks))  #273 (line in Coconut source)



        if _coconut_match_check_4 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chunkToMusic:', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




@_coconut_tco  #276 (line in Coconut source)
def restructure(music: Music[T.Any]) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #276 (line in Coconut source)
    """
    restructure :: ToMusic1 a => Music a -> Music (Pitch, Volume)
    -- the same notes, as melodies and chords
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(chord)(  #281 (line in Coconut source)
        (instrument(name, removeZeros(chunkToMusic(chunkEvents(events))))  #282 (line in Coconut source)
        for name, events in splitByInst(perform(music))))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restructure)  #276 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def fromMidi2(midi: Midi) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #287 (line in Coconut source)
    """
    fromMidi2 :: Midi -> Music (Pitch, Volume)
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(restructure)(fromMidi(midi))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMidi2)  #287 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "fromMidi",  #295 (line in Coconut source)
    "Chunk",  #296 (line in Coconut source)
    "ChunkPar",  #297 (line in Coconut source)
    "ChunkSeq",  #298 (line in Coconut source)
    "ChunkChord",  #299 (line in Coconut source)
    "ChunkEvent",  #300 (line in Coconut source)
    "ChunkRest",  #301 (line in Coconut source)
    "chunkOnset",  #302 (line in Coconut source)
    "chunkEnd",  #303 (line in Coconut source)
    "chunkDur",  #304 (line in Coconut source)
    "chunkEvents",  #305 (line in Coconut source)
    "chunkToMusic",  #306 (line in Coconut source)
    "restructure",  #307 (line in Coconut source)
    "fromMidi2"]  #308 (line in Coconut source)
