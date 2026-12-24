#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10d7da79

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Euterpea/IO/MIDI/MEvent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.MIDI.MEvent (the Euterpea package): music as it's performed,
which is a list of when each note is played, and how.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import heapq as _heapq  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.num import Rational  #9 (line in Coconut source)
from prelude.base.num import round  #9 (line in Coconut source)
from prelude.Euterpea.Music import MF  #10 (line in Coconut source)
from prelude.Euterpea.Music import MP  #10 (line in Coconut source)
from prelude.Euterpea.Music import NF  #10 (line in Coconut source)
from prelude.Euterpea.Music import P  #10 (line in Coconut source)
from prelude.Euterpea.Music import PP  #10 (line in Coconut source)
from prelude.Euterpea.Music import PPP  #10 (line in Coconut source)
from prelude.Euterpea.Music import SF  #10 (line in Coconut source)
from prelude.Euterpea.Music import AbsPitch  #10 (line in Coconut source)
from prelude.Euterpea.Music import Accelerando  #10 (line in Coconut source)
from prelude.Euterpea.Music import Accent  #10 (line in Coconut source)
from prelude.Euterpea.Music import AcousticGrandPiano  #10 (line in Coconut source)
from prelude.Euterpea.Music import Art  #10 (line in Coconut source)
from prelude.Euterpea.Music import Control  #10 (line in Coconut source)
from prelude.Euterpea.Music import Crescendo  #10 (line in Coconut source)
from prelude.Euterpea.Music import Diminuendo  #10 (line in Coconut source)
from prelude.Euterpea.Music import Dur  #10 (line in Coconut source)
from prelude.Euterpea.Music import Dyn  #10 (line in Coconut source)
from prelude.Euterpea.Music import FF  #10 (line in Coconut source)
from prelude.Euterpea.Music import FFF  #10 (line in Coconut source)
from prelude.Euterpea.Music import Forever  #10 (line in Coconut source)
from prelude.Euterpea.Music import Instrument  #10 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #10 (line in Coconut source)
from prelude.Euterpea.Music import Legato  #10 (line in Coconut source)
from prelude.Euterpea.Music import Loudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import Modify  #10 (line in Coconut source)
from prelude.Euterpea.Music import Music  #10 (line in Coconut source)
from prelude.Euterpea.Music import Music1  #10 (line in Coconut source)
from prelude.Euterpea.Music import Note  #10 (line in Coconut source)
from prelude.Euterpea.Music import Note1  #10 (line in Coconut source)
from prelude.Euterpea.Music import NoteAttribute  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfStdLoudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfTempo  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfVolume  #10 (line in Coconut source)
from prelude.Euterpea.Music import Par  #10 (line in Coconut source)
from prelude.Euterpea.Music import Params  #10 (line in Coconut source)
from prelude.Euterpea.Music import Phrase  #10 (line in Coconut source)
from prelude.Euterpea.Music import PhraseAttribute  #10 (line in Coconut source)
from prelude.Euterpea.Music import Prim  #10 (line in Coconut source)
from prelude.Euterpea.Music import Rest  #10 (line in Coconut source)
from prelude.Euterpea.Music import Ritardando  #10 (line in Coconut source)
from prelude.Euterpea.Music import Seq  #10 (line in Coconut source)
from prelude.Euterpea.Music import Slurred  #10 (line in Coconut source)
from prelude.Euterpea.Music import Staccato  #10 (line in Coconut source)
from prelude.Euterpea.Music import StdLoudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import Tmp  #10 (line in Coconut source)
from prelude.Euterpea.Music import Transpose  #10 (line in Coconut source)
from prelude.Euterpea.Music import Volume  #10 (line in Coconut source)
from prelude.Euterpea.Music import _parts_of  #10 (line in Coconut source)
from prelude.Euterpea.Music import _sequence_of  #10 (line in Coconut source)
from prelude.Euterpea.Music import absPitch  #10 (line in Coconut source)
from prelude.Euterpea.Music import qn  #10 (line in Coconut source)
from prelude.Euterpea.Music import toMusic1  #10 (line in Coconut source)


#: in seconds
if TYPE_CHECKING:  #67 (line in Coconut source)
    PTime = _coconut.TypeAliasType("PTime", 'Rational')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    PTime = _coconut_type_alias('PTime', 'Rational', _coconut.globals())  #67 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    DurT = _coconut.TypeAliasType("DurT", 'Rational')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    DurT = _coconut_type_alias('DurT', 'Rational', _coconut.globals())  #68 (line in Coconut source)



class MEvent(_coconut.typing.NamedTuple("MEvent", [("eTime", 'PTime'), ("eInst", 'InstrumentName'), ("ePitch", 'AbsPitch'), ("eDur", 'DurT'), ("eVol", 'Volume'), ("eParams", '_coconut.typing.Sequence[float]')])):  #71 (line in Coconut source)
    """
    data MEvent = MEvent { eTime :: PTime, eInst :: InstrumentName, ePitch :: AbsPitch, eDur :: DurT, eVol :: Volume, eParams :: [Double] }
    -- one note
    """  #75 (line in Coconut source)


#: type Performance = [MEvent]
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('eTime', 'eInst', 'ePitch', 'eDur', 'eVol', 'eParams')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        eTime: PTime  #71 (line in Coconut source)
        eInst: InstrumentName  #71 (line in Coconut source)
        ePitch: AbsPitch  #71 (line in Coconut source)
        eDur: DurT  #71 (line in Coconut source)
        eVol: Volume  #71 (line in Coconut source)
        eParams: _coconut.typing.Sequence[float]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eTime, eInst, ePitch, eDur, eVol, eParams,) = _coconut.data_field_getters(6)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls, eTime: PTime, eInst: InstrumentName, ePitch: AbsPitch, eDur: DurT, eVol: Volume, eParams: _coconut.typing.Sequence[float]=()):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (eTime, eInst, ePitch, eDur, eVol, eParams))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #71 (line in Coconut source)
        _field_defaults = {"eParams": __new__.__defaults__[0]}  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eTime', 'eInst', 'ePitch', 'eDur', 'eVol', 'eParams'))  #71 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    Performance = _coconut.TypeAliasType("Performance", '_coconut.typing.Sequence[MEvent]')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    Performance = _coconut_type_alias('Performance', '_coconut.typing.Sequence[MEvent]', _coconut.globals())  #79 (line in Coconut source)



class MContext(_coconut.typing.NamedTuple("MContext", [("mcTime", 'PTime'), ("mcInst", 'InstrumentName'), ("mcDur", 'DurT'), ("mcVol", 'Volume'), ("mcTranspose", 'AbsPitch')])):  #82 (line in Coconut source)
    """
    data MContext = MContext { mcTime :: PTime, mcInst :: InstrumentName, mcDur :: DurT, mcVol :: Volume }
    -- what holds where some music is: the time, the instrument, how many
    --  seconds a whole note takes, the volume, and the transposition
    """  #87 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('mcTime', 'mcInst', 'mcDur', 'mcVol', 'mcTranspose')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        mcTime: PTime  #82 (line in Coconut source)
        mcInst: InstrumentName  #82 (line in Coconut source)
        mcDur: DurT  #82 (line in Coconut source)
        mcVol: Volume  #82 (line in Coconut source)
        mcTranspose: AbsPitch  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mcTime, mcInst, mcDur, mcVol, mcTranspose,) = _coconut.data_field_getters(5)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls, mcTime: PTime, mcInst: InstrumentName, mcDur: DurT, mcVol: Volume, mcTranspose: AbsPitch=0):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mcTime, mcInst, mcDur, mcVol, mcTranspose))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #82 (line in Coconut source)
        _field_defaults = {"mcTranspose": __new__.__defaults__[0]}  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mcTime', 'mcInst', 'mcDur', 'mcVol', 'mcTranspose'))  #82 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def merge(one: Performance, other: Performance) -> Performance:  #90 (line in Coconut source)
    """
    merge :: Performance -> Performance -> Performance
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_merged)([one, other])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #90 (line in Coconut source)


def _merged(performances: _coconut.typing.Sequence[Performance]) -> Performance:  #97 (line in Coconut source)
    """All of them at once (what's at the same time in two of them is first in the later one, as in Haskell)."""  #98 (line in Coconut source)
    return list(_heapq.merge(*reversed(performances), key=((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime"))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #97 (line in Coconut source)


def metro(setting: int, d: Dur) -> DurT:  #102 (line in Coconut source)
    """
    metro :: Int -> Dur -> DurT
    -- how many seconds a whole note takes, if there are that many notes of
    --  some duration in a minute
    """  #107 (line in Coconut source)
    return Rational(60) / (setting * Rational(d))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metro)  #102 (line in Coconut source)


_start = MContext(Rational(0), AcousticGrandPiano, metro(120, qn), 127)  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def perform(music: Music[T.Any]) -> Performance:  #114 (line in Coconut source)
    """
    perform :: ToMusic1 a => Music a -> Performance
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(perform1)(toMusic1(music))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform)  #114 (line in Coconut source)


def perform1(music: Music1) -> Performance:  #121 (line in Coconut source)
    """
    perform1 :: Music1 -> Performance
    """  #124 (line in Coconut source)
    return perform1Dur(music)[0]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform1)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def perform1Dur(music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #128 (line in Coconut source)
    """
    perform1Dur :: Music1 -> (Performance, DurT)
    -- also how many seconds it takes
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(musicToMEvents)(_start, music)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform1Dur)  #128 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def musicToMEvents(ctx: MContext, music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #136 (line in Coconut source)
        """
    musicToMEvents :: MContext -> Music1 -> (Performance, DurT)
    """  #136 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #136 (line in Coconut source)
            if _coconut.isinstance(music, _coconut.unhandled_data_type(Seq, 2)[0] or Seq) or _coconut.isinstance(music, _coconut.unhandled_data_type(Par, 2)[0] or Par) or _coconut.isinstance(music, _coconut.unhandled_data_type(Modify, 2)[0] or Modify) or _coconut.isinstance(music, _coconut.unhandled_data_type(Forever, 1)[0] or Forever):  #136 (line in Coconut source)
                pass  #136 (line in Coconut source)
            elif _coconut.isinstance(music, _coconut.unhandled_data_type(Prim, 1)[0] or Prim):  #136 (line in Coconut source)
                _coconut.match_unhandled(music)  #136 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Prim)(music)[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Note, 2)[0] or Note) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Rest, 1)[0] or Rest):  #136 (line in Coconut source)
                    pass  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                _coconut.match_must_be_total(music)  #136 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Rest, 'Rest', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Par, 'Par', 2)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Modify, 'Modify', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Forever, 'Forever', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        if _coconut.isinstance(music, Prim) and _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Prim)(music)[0]  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Note)  #141 (line in Coconut source)
            _coconut_case_d_0 = _coconut.fields_of(Note)(_coconut_case_item_0)[0]  #141 (line in Coconut source)
            x = _coconut.fields_of(Note)(_coconut_case_item_0)[1]  #141 (line in Coconut source)
            return ([noteToMEvent(ctx, _coconut_case_d_0, x),], _coconut_case_d_0 * ctx.mcDur)  #141 (line in Coconut source)
        if _coconut.isinstance(music, Prim) and _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Prim)(music)[0]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Rest)  #142 (line in Coconut source)
            _coconut_case_d_1 = _coconut.fields_of(Rest)(_coconut_case_item_1)[0]  #142 (line in Coconut source)
            return ([], _coconut_case_d_1 * ctx.mcDur)  #142 (line in Coconut source)
        if _coconut.isinstance(music, Seq):  #143 (line in Coconut source)
            _coconut_case_music_0 = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_case_played_0 = [*scan(_coconut_partial(_and_then, ctx), _sequence_of(_coconut_case_music_0), ([], ctx.mcTime)),]  #144 (line in Coconut source)
            return ([event for events, _ in _coconut_case_played_0 for event in events], _coconut_case_played_0[-1][1] - ctx.mcTime)  #145 (line in Coconut source)
        if _coconut.isinstance(music, Par):  #146 (line in Coconut source)
            _coconut_case_music_1 = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_case_played_1 = [musicToMEvents(ctx, m) for m in _parts_of(_coconut_case_music_1)]  #147 (line in Coconut source)
            return (_merged([events for events, _ in _coconut_case_played_1]), max((d for _, d in _coconut_case_played_1)))  #148 (line in Coconut source)
        if _coconut.isinstance(music, Modify):  #149 (line in Coconut source)
            control = _coconut_sentinel  #149 (line in Coconut source)
            _coconut_case_m_0 = _coconut.fields_of(Modify)(music)[1]  #149 (line in Coconut source)
            return _modified(ctx, control, _coconut_case_m_0)  #149 (line in Coconut source)
        if _coconut.isinstance(music, Forever):  #150 (line in Coconut source)
            raise ValueError("music that never ends can't be performed (cut can make it end)")  #151 (line in Coconut source)


        raise _coconut.NotImplementedError  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 ctx, music', {"ctx": 'MContext', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #139 (line in Coconut source)
    def musicToMEvents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    musicToMEvents :: MContext -> Music1 -> (Performance, DurT)
    """  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Prim):  #141 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Note):  #141 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Note, 'Note', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #141 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_3[0]  #141 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #141 (line in Coconut source)
                                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                    _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #141 (line in Coconut source)
                d = _coconut_match_set_name_d  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)

                return ([noteToMEvent(ctx, d, x),], d * ctx.mcDur)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Prim):  #142 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #142 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #142 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Rest):  #142 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Rest, 'Rest', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #142 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_7[0]  #142 (line in Coconut source)
                                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                    _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #142 (line in Coconut source)
                d = _coconut_match_set_name_d  #142 (line in Coconut source)

                return ([], d * ctx.mcDur)  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("music" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctx")  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("music")  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #143 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_8  #143 (line in Coconut source)
                    _coconut_match_set_name_music = _coconut_match_temp_9  #143 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #143 (line in Coconut source)
                music = _coconut_match_set_name_music  #143 (line in Coconut source)

                played = [*scan(_coconut_partial(_and_then, ctx), _sequence_of(music), ([], ctx.mcTime)),]  #144 (line in Coconut source)
                return ([event for events, _ in played for event in events], played[-1][1] - ctx.mcTime)  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("music" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctx")  #146 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("music")  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Par):  #146 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_11  #146 (line in Coconut source)
                    _coconut_match_set_name_music = _coconut_match_temp_12  #146 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Par, 'Par', 2)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #146 (line in Coconut source)
                music = _coconut_match_set_name_music  #146 (line in Coconut source)

                played = [musicToMEvents(ctx, m) for m in _parts_of(music)]  #147 (line in Coconut source)
                return (_merged([events for events, _ in played]), max((d for _, d in played)))  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Modify):  #149 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Modify, 'Modify', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_15[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #149 (line in Coconut source)
                control = _coconut_match_set_name_control  #149 (line in Coconut source)
                m = _coconut_match_set_name_m  #149 (line in Coconut source)

                return _coconut_tail_call_of(_modified)(ctx, control, m)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2:  #150 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Forever):  #150 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Forever, 'Forever', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)

                raise ValueError("music that never ends can't be performed (cut can make it end)")  #151 (line in Coconut source)



        if _coconut_match_check_0 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def musicToMEvents:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




def _and_then(ctx: MContext, before: (_coconut.typing.Tuple[Performance, PTime]), music: Music1) -> (_coconut.typing.Tuple[Performance, PTime]):  #154 (line in Coconut source)
    """What's played after something that ended at some time, and when that ends."""  #155 (line in Coconut source)
    events, d = musicToMEvents(ctx._replace(mcTime=before[1]), music)  #156 (line in Coconut source)
    return (events, before[1] + d)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #154 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _modified(ctx: MContext, control: Control, music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #160 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, OfTempo, 'OfTempo', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Transpose, 'Transpose', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Instrument, 'Instrument', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Phrase, 'Phrase', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        if _coconut.isinstance(control, OfTempo):  #162 (line in Coconut source)
            ratio = _coconut.fields_of(OfTempo)(control)[0]  #162 (line in Coconut source)
            _coconut_case_m_1 = music  #162 (line in Coconut source)
            return musicToMEvents(ctx._replace(mcDur=ctx.mcDur / Rational(ratio)), _coconut_case_m_1)  #162 (line in Coconut source)
        if _coconut.isinstance(control, Transpose):  #163 (line in Coconut source)
            steps = _coconut.fields_of(Transpose)(control)[0]  #163 (line in Coconut source)
            _coconut_case_m_2 = music  #163 (line in Coconut source)
            return musicToMEvents(ctx._replace(mcTranspose=ctx.mcTranspose + steps), _coconut_case_m_2)  #163 (line in Coconut source)
        if _coconut.isinstance(control, Instrument):  #164 (line in Coconut source)
            name = _coconut.fields_of(Instrument)(control)[0]  #164 (line in Coconut source)
            _coconut_case_m_3 = music  #164 (line in Coconut source)
            return musicToMEvents(ctx._replace(mcInst=name), _coconut_case_m_3)  #164 (line in Coconut source)
        if _coconut.isinstance(control, Phrase):  #165 (line in Coconut source)
            attributes = _coconut.fields_of(Phrase)(control)[0]  #165 (line in Coconut source)
            _coconut_case_m_4 = music  #165 (line in Coconut source)
            return phraseToMEvents(ctx, attributes, _coconut_case_m_4)  #165 (line in Coconut source)
# (keys and custom controls don't change how it's played)
        _coconut_case_m_5 = music  #167 (line in Coconut source)
        return musicToMEvents(ctx, _coconut_case_m_5)  #167 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('3 ctx, control, music', {"ctx": 'MContext', "control": 'Control', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #161 (line in Coconut source)
    def _modified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OfTempo):  #162 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, OfTempo, 'OfTempo', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_19  #162 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_20[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #162 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #162 (line in Coconut source)
                m = _coconut_match_set_name_m  #162 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx._replace(mcDur=ctx.mcDur / Rational(ratio)), m)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #163 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Transpose):  #163 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Transpose, 'Transpose', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22  #163 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_steps = _coconut_match_temp_23[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #163 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #163 (line in Coconut source)
                m = _coconut_match_set_name_m  #163 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx._replace(mcTranspose=ctx.mcTranspose + steps), m)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Instrument):  #164 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Instrument, 'Instrument', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #164 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #164 (line in Coconut source)
                name = _coconut_match_set_name_name  #164 (line in Coconut source)
                m = _coconut_match_set_name_m  #164 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx._replace(mcInst=name), m)  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #165 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Phrase):  #165 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Phrase, 'Phrase', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_28  #165 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_29[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #165 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #165 (line in Coconut source)
                m = _coconut_match_set_name_m  #165 (line in Coconut source)

                return _coconut_tail_call_of(phraseToMEvents)(ctx, attributes, m)  #165 (line in Coconut source)


        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #167 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_30  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #167 (line in Coconut source)
                m = _coconut_match_set_name_m  #167 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx, m)  #167 (line in Coconut source)



        if _coconut_match_check_1 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _modified:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _with_attribute(attribute: NoteAttribute, event: MEvent) -> MEvent:  #170 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, OfVolume, 'OfVolume', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Params, 'Params', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(attribute, OfVolume):  #172 (line in Coconut source)
            v = _coconut.fields_of(OfVolume)(attribute)[0]  #172 (line in Coconut source)
            return event._replace(eVol=v)  #172 (line in Coconut source)
        if _coconut.isinstance(attribute, Params):  #173 (line in Coconut source)
            params = _coconut.fields_of(Params)(attribute)[0]  #173 (line in Coconut source)
            return event._replace(eParams=params)  #173 (line in Coconut source)
        return event  #174 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('1 attribute, event', {"attribute": 'NoteAttribute', "event": 'MEvent', "return": 'MEvent'})  #171 (line in Coconut source)
    def _with_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, OfVolume):  #172 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, OfVolume, 'OfVolume', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_32  #172 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_33[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                v = _coconut_match_set_name_v  #172 (line in Coconut source)
                event = _coconut_match_set_name_event  #172 (line in Coconut source)

                return _coconut_tail_call_of(event._replace)(eVol=v)  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Params):  #173 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Params, 'Params', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_35  #173 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_36[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                params = _coconut_match_set_name_params  #173 (line in Coconut source)
                event = _coconut_match_set_name_event  #173 (line in Coconut source)

                return _coconut_tail_call_of(event._replace)(eParams=params)  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #174 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_37  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_2 = True  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                event = _coconut_match_set_name_event  #174 (line in Coconut source)

                return event  #174 (line in Coconut source)



        if _coconut_match_check_2 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_attribute:', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




def noteToMEvent(ctx: MContext, d: Dur, x: Note1) -> MEvent:  #177 (line in Coconut source)
    """
    noteToMEvent :: MContext -> Dur -> (Pitch, [NoteAttribute]) -> MEvent
    """  #180 (line in Coconut source)
    p, attributes = x  #181 (line in Coconut source)
    event = MEvent(ctx.mcTime, ctx.mcInst, absPitch(p) + ctx.mcTranspose, d * ctx.mcDur, ctx.mcVol)  #182 (line in Coconut source)
    return reduce(flip(_with_attribute), reversed(attributes), event)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noteToMEvent)  #177 (line in Coconut source)


_loudnesses: T.Dict[StdLoudness, int] = {  #186 (line in Coconut source)
    PPP: 40, PP: 50, P: 60, MP: 70, SF: 80, MF: 90, NF: 100, FF: 110, FFF: 120}  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


def _stretched(played: (_coconut.typing.Tuple[Performance, DurT]), x: Dur) -> (_coconut.typing.Tuple[Performance, DurT]):  #191 (line in Coconut source)
    """Slower and slower, so that it takes that much more of its time."""  #192 (line in Coconut source)
    events, d = played  #193 (line in Coconut source)
    if not events or not d:  #194 (line in Coconut source)
        return played  #195 (line in Coconut source)
    start, ratio = events[0].eTime, Rational(x) / d  #196 (line in Coconut source)

    @_coconut_tco  #198 (line in Coconut source)
    def later(event: MEvent) -> MEvent:  #198 (line in Coconut source)
        since = event.eTime - start  #199 (line in Coconut source)
        return _coconut_tail_call_of(event._replace)(  #200 (line in Coconut source)
            eTime=(1 + since * ratio) * since + start,  #201 (line in Coconut source)
            eDur=(1 + (2 * since + event.eDur) * ratio) * event.eDur)  #202 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(later, None, lambda: {"MEvent": lambda: MEvent})  #198 (line in Coconut source)


    return ([later(event) for event in events], (1 + x) * d)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stretched)  #191 (line in Coconut source)


def _inflated(played: (_coconut.typing.Tuple[Performance, DurT]), x: Dur) -> (_coconut.typing.Tuple[Performance, DurT]):  #208 (line in Coconut source)
    """Louder and louder."""  #209 (line in Coconut source)
    events, d = played  #210 (line in Coconut source)
    if not events or not d:  #211 (line in Coconut source)
        return played  #212 (line in Coconut source)
    start, ratio = events[0].eTime, Rational(x) / d  #213 (line in Coconut source)
    return ([e._replace(eVol=round((1 + (e.eTime - start) * ratio) * e.eVol)) for e in events], d)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflated)  #208 (line in Coconut source)


def _held(played: (_coconut.typing.Tuple[Performance, DurT]), x: Dur, which: _coconut.typing.Callable[[MEvent], bool]=lambda _: True) -> (_coconut.typing.Tuple[Performance, DurT]):  #217 (line in Coconut source)
    """With some notes that many times as long, without changing when the others start."""  #218 (line in Coconut source)
    return ([e._replace(eDur=x * e.eDur) if which(e) else e for e in played[0]], played[1])  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_held)  #217 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def _with_phrase(attribute: PhraseAttribute, played: (_coconut.typing.Tuple[Performance, DurT])) -> (_coconut.typing.Tuple[Performance, DurT]):  #222 (line in Coconut source)
        """What an attribute does to what's played."""  #222 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Accent, 'Accent', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Crescendo, 'Crescendo', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Diminuendo, 'Diminuendo', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Ritardando, 'Ritardando', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Accelerando, 'Accelerando', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Staccato, 'Staccato', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Legato, 'Legato', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Slurred, 'Slurred', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_item_2 = played  #225 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #225 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Dyn)(attribute)[0]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Accent)  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #225 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #225 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Accent)(_coconut_case_item_3)[0]  #225 (line in Coconut source)
            events = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            d = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            return ([e._replace(eVol=round(_coconut_case_x_0 * e.eVol)) for e in events], d)  #225 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #226 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Dyn)(attribute)[0]  #226 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Crescendo)  #226 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Crescendo)(_coconut_case_item_4)[0]  #226 (line in Coconut source)
            return _inflated(played, _coconut_case_x_1)  #226 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #227 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Dyn)(attribute)[0]  #227 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Diminuendo)  #227 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Diminuendo)(_coconut_case_item_5)[0]  #227 (line in Coconut source)
            return _inflated(played, -_coconut_case_x_2)  #227 (line in Coconut source)
        if _coconut.isinstance(attribute, Tmp) and _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(Tmp)(attribute)[0]  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Ritardando)  #228 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(Ritardando)(_coconut_case_item_6)[0]  #228 (line in Coconut source)
            return _stretched(played, _coconut_case_x_3)  #228 (line in Coconut source)
        if _coconut.isinstance(attribute, Tmp) and _coconut.bool():  #229 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Tmp)(attribute)[0]  #229 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Accelerando)  #229 (line in Coconut source)
            _coconut_case_x_4 = _coconut.fields_of(Accelerando)(_coconut_case_item_7)[0]  #229 (line in Coconut source)
            return _stretched(played, -_coconut_case_x_4)  #229 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #230 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(Art)(attribute)[0]  #230 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Staccato)  #230 (line in Coconut source)
            _coconut_case_x_5 = _coconut.fields_of(Staccato)(_coconut_case_item_8)[0]  #230 (line in Coconut source)
            return _held(played, _coconut_case_x_5)  #230 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #231 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Art)(attribute)[0]  #231 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Legato)  #231 (line in Coconut source)
            _coconut_case_x_6 = _coconut.fields_of(Legato)(_coconut_case_item_9)[0]  #231 (line in Coconut source)
            return _held(played, _coconut_case_x_6)  #231 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #232 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Art)(attribute)[0]  #232 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Slurred)  #232 (line in Coconut source)
            _coconut_case_x_7 = _coconut.fields_of(Slurred)(_coconut_case_item_10)[0]  #232 (line in Coconut source)
            last_start = max(map(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), played[0]), default=0)  #233 (line in Coconut source)
            return _held(played, _coconut_case_x_7, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((_coconut_complex_partial(_coconut.operator.lt, {1: last_start}, 2, ())), 0, False)))  #234 (line in Coconut source)
# (ornaments and the other articulations aren't played)
        return played  #236 (line in Coconut source)


else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('1 attribute, played', {"attribute": 'PhraseAttribute', "played": '(_coconut.typing.Tuple[Performance, DurT])', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #223 (line in Coconut source)
    def _with_phrase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """What an attribute does to what's played."""  #222 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_3:  #225 (line in Coconut source)
            if _coconut_match_args_len == 2:  #225 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #225 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_38, Dyn)) and ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #225 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    _coconut_match_set_name_events = _coconut_match_temp_39[0]  #225 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_39[1]  #225 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40[0]  #225 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, Accent):  #225 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Accent, 'Accent', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #225 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_42[0]  #225 (line in Coconut source)
                                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                    _coconut_match_check_3 = True  #225 (line in Coconut source)
            if _coconut_match_check_3:  #225 (line in Coconut source)
                x = _coconut_match_set_name_x  #225 (line in Coconut source)
                events = _coconut_match_set_name_events  #225 (line in Coconut source)
                d = _coconut_match_set_name_d  #225 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #225 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_phrase:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)

                return ([e._replace(eVol=round(x * e.eVol)) for e in events], d)  #225 (line in Coconut source)

        if not _coconut_match_check_3:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Dyn):  #226 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_44  #226 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #226 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45[0]  #226 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_46, Crescendo):  #226 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Crescendo, 'Crescendo', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #226 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_47[0]  #226 (line in Coconut source)
                                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                    _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)
                played = _coconut_match_set_name_played  #226 (line in Coconut source)

                return _coconut_tail_call_of(_inflated)(played, x)  #226 (line in Coconut source)

        if not _coconut_match_check_3:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Dyn):  #227 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_49  #227 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #227 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50[0]  #227 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, Diminuendo):  #227 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Diminuendo, 'Diminuendo', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                            if _coconut_match_temp_52 is not None:  #227 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_52[0]  #227 (line in Coconut source)
                                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                    _coconut_match_check_3 = True  #227 (line in Coconut source)
            if _coconut_match_check_3:  #227 (line in Coconut source)
                x = _coconut_match_set_name_x  #227 (line in Coconut source)
                played = _coconut_match_set_name_played  #227 (line in Coconut source)

                return _coconut_tail_call_of(_inflated)(played, -x)  #227 (line in Coconut source)

        if not _coconut_match_check_3:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Tmp):  #228 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_54  #228 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #228 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #228 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, Ritardando):  #228 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Ritardando, 'Ritardando', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #228 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_57[0]  #228 (line in Coconut source)
                                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                    _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)
                played = _coconut_match_set_name_played  #228 (line in Coconut source)

                return _coconut_tail_call_of(_stretched)(played, x)  #228 (line in Coconut source)

        if not _coconut_match_check_3:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Tmp):  #229 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_59  #229 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #229 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #229 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_61, Accelerando):  #229 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Accelerando, 'Accelerando', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                            if _coconut_match_temp_62 is not None:  #229 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_62[0]  #229 (line in Coconut source)
                                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                    _coconut_match_check_3 = True  #229 (line in Coconut source)
            if _coconut_match_check_3:  #229 (line in Coconut source)
                x = _coconut_match_set_name_x  #229 (line in Coconut source)
                played = _coconut_match_set_name_played  #229 (line in Coconut source)

                return _coconut_tail_call_of(_stretched)(played, -x)  #229 (line in Coconut source)

        if not _coconut_match_check_3:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Art):  #230 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, Art, 'Art', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_64  #230 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #230 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65[0]  #230 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_66, Staccato):  #230 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Staccato, 'Staccato', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #230 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_67[0]  #230 (line in Coconut source)
                                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                    _coconut_match_check_3 = True  #230 (line in Coconut source)
            if _coconut_match_check_3:  #230 (line in Coconut source)
                x = _coconut_match_set_name_x  #230 (line in Coconut source)
                played = _coconut_match_set_name_played  #230 (line in Coconut source)

                return _coconut_tail_call_of(_held)(played, x)  #230 (line in Coconut source)

        if not _coconut_match_check_3:  #231 (line in Coconut source)
            if not TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Art)) if 1 <= _coconut_match_args_len <= 2 else False  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #231 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Art):  #231 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, Art, 'Art', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                        _coconut_match_set_name_played = _coconut_match_temp_69  #231 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #231 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_temp_70[0]  #231 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_71, Legato):  #231 (line in Coconut source)
                                _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, Legato, 'Legato', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                                if _coconut_match_temp_72 is not None:  #231 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_72[0]  #231 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                        _coconut_match_check_3 = True  #231 (line in Coconut source)
                if _coconut_match_check_3:  #231 (line in Coconut source)
                    x = _coconut_match_set_name_x  #231 (line in Coconut source)
                    played = _coconut_match_set_name_played  #231 (line in Coconut source)

                    return _coconut_tail_call_of(_held)(played, x)  #231 (line in Coconut source)

        if not _coconut_match_check_3:  #232 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #232 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #232 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Art):  #232 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Art, 'Art', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                        _coconut_match_set_name_played = _coconut_match_temp_74  #232 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #232 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_match_temp_75[0]  #232 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_76, Slurred):  #232 (line in Coconut source)
                                _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Slurred, 'Slurred', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                                if _coconut_match_temp_77 is not None:  #232 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_77[0]  #232 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                        _coconut_match_check_3 = True  #232 (line in Coconut source)
                if _coconut_match_check_3:  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  #232 (line in Coconut source)
                    played = _coconut_match_set_name_played  #232 (line in Coconut source)

                    last_start = max(map(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), played[0]), default=0)  #233 (line in Coconut source)
                    return _coconut_tail_call_of(_held)(played, x, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((_coconut_complex_partial(_coconut.operator.lt, {1: last_start}, 2, ())), 0, False)))  #234 (line in Coconut source)


        if not _coconut_match_check_3:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #236 (line in Coconut source)
                _coconut_match_set_name_played = _coconut_match_temp_78  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_3 = True  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                played = _coconut_match_set_name_played  #236 (line in Coconut source)

                return played  #236 (line in Coconut source)



        if _coconut_match_check_3 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_phrase:', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def phraseToMEvents(ctx: MContext, attributes: _coconut.typing.Sequence[PhraseAttribute], music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #239 (line in Coconut source)
        """
    phraseToMEvents :: MContext -> [PhraseAttribute] -> Music1 -> (Performance, DurT)
    """  #239 (line in Coconut source)

        _coconut_case_fields_30 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, OfStdLoudness, 'OfStdLoudness', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Loudness, 'Loudness', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) == 0:  #244 (line in Coconut source)
            _coconut_case_m_6 = music  #244 (line in Coconut source)
            return musicToMEvents(ctx, _coconut_case_m_6)  #244 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1 and _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_item_11 = attributes[0]  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Dyn)  #245 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(Dyn)(_coconut_case_item_11)[0]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, OfStdLoudness)  #245 (line in Coconut source)
            loudness = _coconut.fields_of(OfStdLoudness)(_coconut_case_item_12)[0]  #245 (line in Coconut source)
            _coconut_case_others_0 = _coconut.list(attributes)[1:]  #245 (line in Coconut source)
            _coconut_case_m_7 = music  #245 (line in Coconut source)
            return phraseToMEvents(ctx._replace(mcVol=_loudnesses[loudness]), _coconut_case_others_0, _coconut_case_m_7)  #246 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1 and _coconut.bool():  #247 (line in Coconut source)
            _coconut_case_item_13 = attributes[0]  # pyright: ignore[reportGeneralTypeIssues]  #247 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Dyn)  #247 (line in Coconut source)
            _coconut_case_item_14 = _coconut.fields_of(Dyn)(_coconut_case_item_13)[0]  #247 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Loudness)  #247 (line in Coconut source)
            x = _coconut.fields_of(Loudness)(_coconut_case_item_14)[0]  #247 (line in Coconut source)
            _coconut_case_others_1 = _coconut.list(attributes)[1:]  #247 (line in Coconut source)
            _coconut_case_m_8 = music  #247 (line in Coconut source)
            return phraseToMEvents(ctx._replace(mcVol=round(x)), _coconut_case_others_1, _coconut_case_m_8)  #247 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1:  #248 (line in Coconut source)
            attribute = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_case_others_2 = _coconut.list(attributes)[1:]  #248 (line in Coconut source)
            _coconut_case_m_9 = music  #248 (line in Coconut source)
            return _with_phrase(attribute, phraseToMEvents(ctx, _coconut_case_others_2, _coconut_case_m_9))  #248 (line in Coconut source)


        raise _coconut.NotImplementedError  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('3 ctx, attributes, music', {"ctx": 'MContext', "attributes": '_coconut.typing.Sequence[PhraseAttribute]', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #242 (line in Coconut source)
    def phraseToMEvents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
        """
    phraseToMEvents :: MContext -> [PhraseAttribute] -> Music1 -> (Performance, DurT)
    """  #239 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #239 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #239 (line in Coconut source)
        while True:  #239 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #239 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
            if not _coconut_match_check_4:  #244 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #244 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[1]  #244 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #244 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list) or _coconut.isinstance(_coconut_match_temp_79, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_79) == 0):  #244 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_80  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_4 = True  #244 (line in Coconut source)
                if _coconut_match_check_4:  #244 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #244 (line in Coconut source)
                    m = _coconut_match_set_name_m  #244 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_79, _coconut.str_like_types)):  #244 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def phraseToMEvents:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)

                    return _coconut_tail_call_of(musicToMEvents)(ctx, m)  #244 (line in Coconut source)

            if not _coconut_match_check_4:  #245 (line in Coconut source)
                if not TYPE_CHECKING:  #245 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #245 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #245 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #245 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_args[1]  #245 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #245 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list) or _coconut.isinstance(_coconut_match_temp_81, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_81) >= 1):  #245 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_81[0]  #245 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_82  #245 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Dyn):  #245 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                _coconut_match_temp_85 = _coconut.list(_coconut_match_temp_81)[1:]  #245 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #245 (line in Coconut source)
                                    _coconut_match_temp_86 = _coconut_match_temp_84[0]  #245 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_85  #245 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_86, OfStdLoudness):  #245 (line in Coconut source)
                                        _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, OfStdLoudness, 'OfStdLoudness', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                        if _coconut_match_temp_87 is not None:  #245 (line in Coconut source)
                                            _coconut_match_set_name_loudness = _coconut_match_temp_87[0]  #245 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                                _coconut_match_check_4 = True  #245 (line in Coconut source)
                    if _coconut_match_check_4:  #245 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #245 (line in Coconut source)
                        loudness = _coconut_match_set_name_loudness  #245 (line in Coconut source)
                        others = _coconut_match_set_name_others  #245 (line in Coconut source)
                        m = _coconut_match_set_name_m  #245 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_81, _coconut.str_like_types)):  #245 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def phraseToMEvents:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)

                        try:  #246 (line in Coconut source)
                            _coconut_tre_check_0 = phraseToMEvents is _coconut_recursive_func_0  #246 (line in Coconut source)
                        except _coconut.NameError:  #246 (line in Coconut source)
                            _coconut_tre_check_0 = False  #246 (line in Coconut source)
                        if _coconut_tre_check_0:  #246 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ctx._replace(mcVol=_loudnesses[loudness]), others, m)  #246 (line in Coconut source)
                            continue  #246 (line in Coconut source)
                        else:  #246 (line in Coconut source)
                            return _coconut_tail_call_of(phraseToMEvents)(ctx._replace(mcVol=_loudnesses[loudness]), others, m)  #246 (line in Coconut source)


            if not _coconut_match_check_4:  #247 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #247 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #247 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_args[1]  #247 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #247 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list) or _coconut.isinstance(_coconut_match_temp_88, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_88) >= 1):  #247 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut_match_temp_88[0]  #247 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_89  #247 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_90, Dyn):  #247 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                                _coconut_match_temp_92 = _coconut.list(_coconut_match_temp_88)[1:]  #247 (line in Coconut source)
                                if _coconut_match_temp_91 is not None:  #247 (line in Coconut source)
                                    _coconut_match_temp_93 = _coconut_match_temp_91[0]  #247 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_92  #247 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_93, Loudness):  #247 (line in Coconut source)
                                        _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_93, Loudness, 'Loudness', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                                        if _coconut_match_temp_94 is not None:  #247 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_94[0]  #247 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #247 (line in Coconut source)
                                                _coconut_match_check_4 = True  #247 (line in Coconut source)
                    if _coconut_match_check_4:  #247 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #247 (line in Coconut source)
                        x = _coconut_match_set_name_x  #247 (line in Coconut source)
                        others = _coconut_match_set_name_others  #247 (line in Coconut source)
                        m = _coconut_match_set_name_m  #247 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_88, _coconut.str_like_types)):  #247 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def phraseToMEvents:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)

                        try:  #247 (line in Coconut source)
                            _coconut_tre_check_0 = phraseToMEvents is _coconut_recursive_func_0  #247 (line in Coconut source)
                        except _coconut.NameError:  #247 (line in Coconut source)
                            _coconut_tre_check_0 = False  #247 (line in Coconut source)
                        if _coconut_tre_check_0:  #247 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ctx._replace(mcVol=round(x)), others, m)  #247 (line in Coconut source)
                            continue  #247 (line in Coconut source)
                        else:  #247 (line in Coconut source)
                            return _coconut_tail_call_of(phraseToMEvents)(ctx._replace(mcVol=round(x)), others, m)  #247 (line in Coconut source)


            if not _coconut_match_check_4:  #248 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #248 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #248 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_args[1]  #248 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #248 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list) or _coconut.isinstance(_coconut_match_temp_95, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_95) >= 1):  #248 (line in Coconut source)
                            _coconut_match_set_name_attribute = _coconut_match_temp_95[0]  #248 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_96  #248 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.list(_coconut_match_temp_95)[1:]  #248 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_97  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_4 = True  #248 (line in Coconut source)
                    if _coconut_match_check_4:  #248 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #248 (line in Coconut source)
                        attribute = _coconut_match_set_name_attribute  #248 (line in Coconut source)
                        others = _coconut_match_set_name_others  #248 (line in Coconut source)
                        m = _coconut_match_set_name_m  #248 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_95, _coconut.str_like_types)):  #248 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def phraseToMEvents:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)

                        return _coconut_tail_call_of(_with_phrase)(attribute, phraseToMEvents(ctx, others, m))  #248 (line in Coconut source)



            if _coconut_match_check_4 is False:  #239 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def phraseToMEvents:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)
            return None  #239 (line in Coconut source)

    _coconut_recursive_func_0 = phraseToMEvents  #239 (line in Coconut source)



__all__ = [  #251 (line in Coconut source)
    "PTime",  #252 (line in Coconut source)
    "DurT",  #253 (line in Coconut source)
    "MEvent",  #254 (line in Coconut source)
    "Performance",  #255 (line in Coconut source)
    "MContext",  #256 (line in Coconut source)
    "merge",  #257 (line in Coconut source)
    "metro",  #258 (line in Coconut source)
    "perform",  #259 (line in Coconut source)
    "perform1",  #260 (line in Coconut source)
    "perform1Dur",  #261 (line in Coconut source)
    "musicToMEvents",  #262 (line in Coconut source)
    "noteToMEvent",  #263 (line in Coconut source)
    "phraseToMEvents"]  #264 (line in Coconut source)
