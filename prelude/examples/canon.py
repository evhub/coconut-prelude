#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9192b341

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/canon.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A round for four voices, as a MIDI file and as sound, with Euterpea.

    python -m prelude.examples.canon canon.mid
    python -m prelude.examples.canon canon.wav

The melody is written once: each voice is the same music, two bars later,
an octave of its own, with its own instrument. For a WAVE file, each
instrument is a signal function: an envelope times an oscillator, whose
frequency vibrates a little.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import sys  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.num import Rational  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Arrow import andThen  #19 (line in Coconut source)
from prelude.Euterpea import AbsPitch  #20 (line in Coconut source)
from prelude.Euterpea import Dur  #20 (line in Coconut source)
from prelude.Euterpea import Flute  #20 (line in Coconut source)
from prelude.Euterpea import InstrMap  #20 (line in Coconut source)
from prelude.Euterpea import InstrumentName  #20 (line in Coconut source)
from prelude.Euterpea import Marimba  #20 (line in Coconut source)
from prelude.Euterpea import Mono  #20 (line in Coconut source)
from prelude.Euterpea import Music  #20 (line in Coconut source)
from prelude.Euterpea import Pitch  #20 (line in Coconut source)
from prelude.Euterpea import SigFun  #20 (line in Coconut source)
from prelude.Euterpea import Table  #20 (line in Coconut source)
from prelude.Euterpea import TenorSax  #20 (line in Coconut source)
from prelude.Euterpea import Vibraphone  #20 (line in Coconut source)
from prelude.Euterpea import Volume  #20 (line in Coconut source)
from prelude.Euterpea import a  #20 (line in Coconut source)
from prelude.Euterpea import apToHz  #20 (line in Coconut source)
from prelude.Euterpea import c  #20 (line in Coconut source)
from prelude.Euterpea import chord  #20 (line in Coconut source)
from prelude.Euterpea import constA  #20 (line in Coconut source)
from prelude.Euterpea import cut  #20 (line in Coconut source)
from prelude.Euterpea import d  #20 (line in Coconut source)
from prelude.Euterpea import dur  #20 (line in Coconut source)
from prelude.Euterpea import e  #20 (line in Coconut source)
from prelude.Euterpea import en  #20 (line in Coconut source)
from prelude.Euterpea import envASR  #20 (line in Coconut source)
from prelude.Euterpea import f  #20 (line in Coconut source)
from prelude.Euterpea import forever  #20 (line in Coconut source)
from prelude.Euterpea import g  #20 (line in Coconut source)
from prelude.Euterpea import hn  #20 (line in Coconut source)
from prelude.Euterpea import instrument  #20 (line in Coconut source)
from prelude.Euterpea import line  #20 (line in Coconut source)
from prelude.Euterpea import offset  #20 (line in Coconut source)
from prelude.Euterpea import osc  #20 (line in Coconut source)
from prelude.Euterpea import oscI  #20 (line in Coconut source)
from prelude.Euterpea import outFileNorm  #20 (line in Coconut source)
from prelude.Euterpea import qn  #20 (line in Coconut source)
from prelude.Euterpea import renderSF  #20 (line in Coconut source)
from prelude.Euterpea import tableSinesN  #20 (line in Coconut source)
from prelude.Euterpea import tempo  #20 (line in Coconut source)
from prelude.Euterpea import times  #20 (line in Coconut source)
from prelude.Euterpea import transpose  #20 (line in Coconut source)
from prelude.Euterpea import writeMidi  #20 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def twice(music: Music[Pitch]) -> Music[Pitch]:  #66 (line in Coconut source)
    return _coconut_tail_call_of(times)(2, music)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twice)  #66 (line in Coconut source)


melody: Music[Pitch] = line([  #69 (line in Coconut source)
    twice(line([c(4, qn), d(4, qn), e(4, qn), c(4, qn)])),  #70 (line in Coconut source)
    twice(line([e(4, qn), f(4, qn), g(4, hn)])),  #71 (line in Coconut source)
    twice(line([g(4, en), a(4, en), g(4, en), f(4, en), e(4, qn), c(4, qn)])),  #72 (line in Coconut source)
    twice(line([c(4, qn), g(3, qn), c(4, hn)]))])  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)

#: each voice's instrument, and how many half steps it's moved by
voices: _coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, AbsPitch])] = [  #77 (line in Coconut source)
    (Flute, 12), (Vibraphone, 0), (TenorSax, 0), (Marimba, -12)]  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def canon(rounds: int) -> Music[Pitch]:  #82 (line in Coconut source)
    """The round, where every voice starts over until it's time to end."""  #83 (line in Coconut source)
    return _coconut_tail_call_of(tempo)(Rational(5, 4), chord(  #84 (line in Coconut source)
        (offset(  #85 (line in Coconut source)
            2 * i,  #86 (line in Coconut source)
            instrument(  #87 (line in Coconut source)
                name, transpose(steps, cut(rounds * dur(melody), forever(melody)))))  #88 (line in Coconut source)
        for i, (name, steps) in enumerate(voices))))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canon)  #82 (line in Coconut source)


sine: Table = tableSinesN(4096, [1,])  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


def player(  #98 (line in Coconut source)
    strengths: _coconut.typing.Sequence[float],  #99 (line in Coconut source)
    attack: float) -> _coconut.typing.Callable[[Dur, AbsPitch, Volume, _coconut.typing.Sequence[float]], Mono]:  #100 (line in Coconut source)
    """An instrument, from how loud each of its partials is, and how many seconds its notes take to start."""  #102 (line in Coconut source)
    table = tableSinesN(4096, strengths)  #103 (line in Coconut source)

    def play(duration: Dur, n: AbsPitch, volume: Volume, _: _coconut.typing.Sequence[float]) -> Mono:  #105 (line in Coconut source)
        seconds = float(duration)  #106 (line in Coconut source)
        vibrato = andThen(constA(5.5), osc(sine, 0)) * 0.004 + 1  #107 (line in Coconut source)
        tone = andThen(apToHz(n) * vibrato, oscI(table, 0))  #108 (line in Coconut source)
        return envASR(attack, seconds, seconds / 2) * tone * (volume / 127 / len(voices))  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(play, None, lambda: {"Dur": lambda: Dur, "AbsPitch": lambda: AbsPitch, "Volume": lambda: Volume, "_coconut": lambda: _coconut, "float": lambda: float, "Mono": lambda: Mono})  #105 (line in Coconut source)


    return play  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(player)  #98 (line in Coconut source)


players: InstrMap[SigFun[T.Any, T.Any]] = [  #114 (line in Coconut source)
    (Flute, player([1, 0.2, 0.05], 0.06)),  #115 (line in Coconut source)
    (Vibraphone, player([1, 0, 0, 0.3], 0.005)),  #116 (line in Coconut source)
    (TenorSax, player([1, 0.7, 0.5, 0.3, 0.2], 0.03)),  #117 (line in Coconut source)
    (Marimba, player([1, 0, 0, 0.5, 0, 0, 0, 0, 0.1], 0.003))]  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def write(path: str, rounds: int) -> IO[Unit]:  #122 (line in Coconut source)
        """Writes the round as whatever kind of file the path is for."""  #122 (line in Coconut source)

        if path.endswith(".wav"):  #125 (line in Coconut source)
            duration, sound = renderSF(canon(rounds), players)  #126 (line in Coconut source)
            return outFileNorm(path, duration, sound)  #127 (line in Coconut source)
        return writeMidi(path, canon(rounds))  #128 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('0 path, rounds', {"path": 'str', "rounds": 'int', "return": 'IO[Unit]'})  #122 (line in Coconut source)
    def write(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """Writes the round as whatever kind of file the path is for."""  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rounds" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #125 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rounds")  #125 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_0  #125 (line in Coconut source)
                _coconut_match_set_name_rounds = _coconut_match_temp_1  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                path = _coconut_match_set_name_path  #125 (line in Coconut source)
                rounds = _coconut_match_set_name_rounds  #125 (line in Coconut source)
                if path.endswith(".wav"):  #125 (line in Coconut source)

                    duration, sound = renderSF(canon(rounds), players)  #126 (line in Coconut source)
                    return _coconut_tail_call_of(outFileNorm)(path, duration, sound)  #127 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rounds" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #128 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rounds")  #128 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_2  #128 (line in Coconut source)
                _coconut_match_set_name_rounds = _coconut_match_temp_3  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                path = _coconut_match_set_name_path  #128 (line in Coconut source)
                rounds = _coconut_match_set_name_rounds  #128 (line in Coconut source)

                return _coconut_tail_call_of(writeMidi)(path, canon(rounds))  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def write', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




if __name__ == "__main__":  #131 (line in Coconut source)
    unIO(write(sys.argv[1], 2))  #132 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "melody",  #136 (line in Coconut source)
    "canon",  #137 (line in Coconut source)
    "players",  #138 (line in Coconut source)
    "write"]  #139 (line in Coconut source)
