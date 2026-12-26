#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6aaeb4ee

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Euterpea/IO/MIDI/ToMidi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.MIDI.ToMidi (the Euterpea package, with ExportMidiFile and
ToMidi2): MIDI files from music.

    writeMidi("tune.mid", line([c(4, qn), d(4, qn), e(4, hn)]))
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Codec.Midi import Channel  #12 (line in Coconut source)
from prelude.Codec.Midi import Message  #12 (line in Coconut source)
from prelude.Codec.Midi import Midi  #12 (line in Coconut source)
from prelude.Codec.Midi import MultiTrack  #12 (line in Coconut source)
from prelude.Codec.Midi import NoteOff  #12 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #12 (line in Coconut source)
from prelude.Codec.Midi import ProgramChange  #12 (line in Coconut source)
from prelude.Codec.Midi import SingleTrack  #12 (line in Coconut source)
from prelude.Codec.Midi import TempoChange  #12 (line in Coconut source)
from prelude.Codec.Midi import Ticks  #12 (line in Coconut source)
from prelude.Codec.Midi import TicksPerBeat  #12 (line in Coconut source)
from prelude.Codec.Midi import Track  #12 (line in Coconut source)
from prelude.Codec.Midi import TrackEnd  #12 (line in Coconut source)
from prelude.Codec.Midi import exportFile  #12 (line in Coconut source)
from prelude.Codec.Midi import fromAbsTime  #12 (line in Coconut source)
from prelude.Codec.Midi import isTrackEnd  #12 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.GeneralMidi import toGM  #30 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import MEvent  #31 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import Performance  #31 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import perform  #31 (line in Coconut source)
from prelude.Euterpea.Music import AcousticBass  #32 (line in Coconut source)
from prelude.Euterpea.Music import AcousticGrandPiano  #32 (line in Coconut source)
from prelude.Euterpea.Music import AcousticGuitarSteel  #32 (line in Coconut source)
from prelude.Euterpea.Music import Flute  #32 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #32 (line in Coconut source)
from prelude.Euterpea.Music import Marimba  #32 (line in Coconut source)
from prelude.Euterpea.Music import Music  #32 (line in Coconut source)
from prelude.Euterpea.Music import Percussion  #32 (line in Coconut source)
from prelude.Euterpea.Music import StringEnsemble1  #32 (line in Coconut source)
from prelude.Euterpea.Music import TenorSax  #32 (line in Coconut source)
from prelude.Euterpea.Music import Vibraphone  #32 (line in Coconut source)
from prelude.Euterpea.Music import Viola  #32 (line in Coconut source)
from prelude.Euterpea.Music import _instruments  #32 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    ProgNum = _coconut.TypeAliasType("ProgNum", 'int')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    ProgNum = _coconut_type_alias('ProgNum', 'int', _coconut.globals())  #49 (line in Coconut source)


#: type UserPatchMap = [(InstrumentName, Channel)]
if TYPE_CHECKING:  #52 (line in Coconut source)
    UserPatchMap = _coconut.TypeAliasType("UserPatchMap", '_coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, Channel])]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    UserPatchMap = _coconut_type_alias('UserPatchMap', '_coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, Channel])]', _coconut.globals())  #52 (line in Coconut source)



#: ticks per beat
division = 96  #56 (line in Coconut source)

#: the channel that's for percussion
_PERCUSSION = 9  #59 (line in Coconut source)
_others: _coconut.typing.Sequence[Channel] = (*range(9), *range(10, 16))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def makeGMMap(names: _coconut.typing.Sequence[InstrumentName]) -> UserPatchMap:  #63 (line in Coconut source)
    """
    makeGMMap :: [InstrumentName] -> UserPatchMap
    -- with a channel for each of the instruments
    """  #67 (line in Coconut source)
    melodic = [name for name in names if name != Percussion]  #68 (line in Coconut source)
    if len(melodic) > len(_others):  #69 (line in Coconut source)
        raise ValueError("makeGMMap: too many instruments.")  #70 (line in Coconut source)
    channels = dict(zip(melodic, _others))  #71 (line in Coconut source)
    return [(name, channels.get(name, _PERCUSSION)) for name in names]  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeGMMap)  #63 (line in Coconut source)


def upmLookup(patches: UserPatchMap, name: InstrumentName) -> (_coconut.typing.Tuple[Channel, ProgNum]):  #75 (line in Coconut source)
    """
    upmLookup :: UserPatchMap -> InstrumentName -> (Channel, ProgNum)
    """  #78 (line in Coconut source)
    channels = [channel for known, channel in patches if known == name]  #79 (line in Coconut source)
    if not channels:  #80 (line in Coconut source)
        raise ValueError(f"instrument {name.name} not in patch map")  #81 (line in Coconut source)
    return (channels[0], toGM(name))  #82 (line in Coconut source)


#: defUpm :: UserPatchMap
if not TYPE_CHECKING: _coconut_lazy_annotate_def(upmLookup)  #75 (line in Coconut source)


defUpm: UserPatchMap = [  #86 (line in Coconut source)
    (AcousticGrandPiano, 0),  #87 (line in Coconut source)
    (Marimba, 1),  #88 (line in Coconut source)
    (Vibraphone, 2),  #89 (line in Coconut source)
    (AcousticBass, 3),  #90 (line in Coconut source)
    (Flute, 4),  #91 (line in Coconut source)
    (TenorSax, 5),  #92 (line in Coconut source)
    (AcousticGuitarSteel, 6),  #93 (line in Coconut source)
    (Viola, 7),  #94 (line in Coconut source)
    (StringEnsemble1, 8),  #95 (line in Coconut source)
    (AcousticGrandPiano, 9)]  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


def splitByInst(events: Performance) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, Performance])]:  #100 (line in Coconut source)
    """
    splitByInst :: [MEvent] -> [(InstrumentName, [MEvent])]
    """  #103 (line in Coconut source)
    return list(collectby(((lambda _coconut_obj: _coconut_obj.eInst) if TYPE_CHECKING else _coconut.operator.attrgetter("eInst")), events).items())  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitByInst)  #100 (line in Coconut source)


def _ticks(seconds: T.Any) -> Ticks:  #107 (line in Coconut source)
    return round(seconds * 2 * division)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ticks)  #107 (line in Coconut source)


def _messages(  #110 (line in Coconut source)
    channel: Channel,  #111 (line in Coconut source)
    index: int,  #112 (line in Coconut source)
    event: MEvent) -> _coconut.typing.Sequence[((_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int, int]), Message]))]:  #113 (line in Coconut source)
    """
    A note's start and end, with what puts them in order: a note ends
    before one that starts then, unless it takes no time.
    """  #118 (line in Coconut source)
    volume = max(0, min(127, event.eVol))  #119 (line in Coconut source)
    return [  #120 (line in Coconut source)
        ((_ticks(event.eTime), index, 0), NoteOn(channel, event.ePitch, volume)), (  #121 (line in Coconut source)
            (_ticks(event.eTime + event.eDur), index, 1),  #123 (line in Coconut source)
            NoteOff(channel, event.ePitch, volume))]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_messages)  #110 (line in Coconut source)


def mevsToMessages(  #129 (line in Coconut source)
    patches: UserPatchMap,  #130 (line in Coconut source)
    name: InstrumentName,  #131 (line in Coconut source)
    events: Performance  #132 (line in Coconut source)
    ) -> Track[Ticks]:  #133 (line in Coconut source)
    """
    mevsToMessages :: UserPatchMap -> (InstrumentName, [MEvent]) -> [MidiEvent]
    -- with times from the start
    """  #137 (line in Coconut source)
    channel, program = upmLookup(patches, name)  #138 (line in Coconut source)
    notes = [  #139 (line in Coconut source)
        message  #140 (line in Coconut source)
        for i, event in enumerate(events)  #141 (line in Coconut source)
        for message in _messages(channel, i, event)]  #142 (line in Coconut source)
    return [  #144 (line in Coconut source)
        (0, ProgramChange(channel, program)),  #145 (line in Coconut source)
        (0, TempoChange(500000)),  #146 (line in Coconut source)
        *((when, message) for (when, _, _), message in sorted(notes, key=_coconut.operator.itemgetter((0))))]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mevsToMessages)  #129 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def toMidi(events: Performance) -> Midi:  #151 (line in Coconut source)
    """
    toMidi :: [MEvent] -> Midi
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(toMidiUPM)(defUpm, events)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMidi)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def toMidiUPM(patches: UserPatchMap, events: Performance) -> Midi:  #158 (line in Coconut source)
    """
    toMidiUPM :: UserPatchMap -> [MEvent] -> Midi
    -- with those channels, if they have all of the instruments
    """  #162 (line in Coconut source)
    split = [(resolveInstrumentName(name), found) for name, found in splitByInst(events)]  #163 (line in Coconut source)
    names = [name for name, _ in split]  #164 (line in Coconut source)
    known = {name for name, _ in patches}  #165 (line in Coconut source)
    channels = patches if known.issuperset(names) else makeGMMap(names)  #166 (line in Coconut source)
    return _coconut_tail_call_of(Midi)(  #167 (line in Coconut source)
        SingleTrack() if len(split) == 1 else MultiTrack(),  #168 (line in Coconut source)
        TicksPerBeat(division),  #169 (line in Coconut source)
        [fromAbsTime(mevsToMessages(channels, name, found)) for name, found in split])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMidiUPM)  #158 (line in Coconut source)


def resolveInstrumentName(name: InstrumentName) -> InstrumentName:  #174 (line in Coconut source)
    """
    resolveInstrumentName :: InstrumentName -> InstrumentName
    -- a custom instrument whose name starts with one of General MIDI's is
    --  that one (toMidi does this itself, so there's no writeMidi2)
    """  #179 (line in Coconut source)
    if name.number >= 0:  #180 (line in Coconut source)
        return name  #181 (line in Coconut source)
    first = name.name.split(" ")[0]  #182 (line in Coconut source)
    return next(iter((known for known in _instruments if known.name == first)), name)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveInstrumentName)  #174 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def exportMidiFile(path: str, midi: Midi) -> IO[Unit]:  #186 (line in Coconut source)
    """
    exportMidiFile :: FilePath -> Midi -> IO ()
    -- (tracks that don't say where they end do so a beat after)
    """  #190 (line in Coconut source)
    ended = [  #191 (line in Coconut source)
        track if track and isTrackEnd(track[-1][1]) else [*track, (96, TrackEnd())]  #192 (line in Coconut source)
        for track in midi.tracks]  #193 (line in Coconut source)
    return _coconut_tail_call_of(exportFile)(path, midi._replace(tracks=ended))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exportMidiFile)  #186 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def writeMidi(path: str, music: Music[T.Any]) -> IO[Unit]:  #198 (line in Coconut source)
    """
    writeMidi :: ToMusic1 a => FilePath -> Music a -> IO ()
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: toMidi(perform(music))).__bind__)(_coconut_partial(exportMidiFile, path))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeMidi)  #198 (line in Coconut source)


__all__ = [  #205 (line in Coconut source)
    "ProgNum",  #206 (line in Coconut source)
    "UserPatchMap",  #207 (line in Coconut source)
    "division",  #208 (line in Coconut source)
    "makeGMMap",  #209 (line in Coconut source)
    "upmLookup",  #210 (line in Coconut source)
    "defUpm",  #211 (line in Coconut source)
    "splitByInst",  #212 (line in Coconut source)
    "mevsToMessages",  #213 (line in Coconut source)
    "toMidi",  #214 (line in Coconut source)
    "toMidiUPM",  #215 (line in Coconut source)
    "resolveInstrumentName",  #216 (line in Coconut source)
    "exportMidiFile",  #217 (line in Coconut source)
    "writeMidi"]  #218 (line in Coconut source)
