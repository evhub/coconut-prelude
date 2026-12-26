#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59ca8a07

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Animation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Animation (from the clay package): animations, whose frames are Clay.Stylesheet's keyframes.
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



from prelude.Clay.Property import cssNumberText  #5 (line in Coconut source)
from prelude.Clay.Property import Number  #5 (line in Coconut source)
from prelude.Clay.Property import Value  #5 (line in Coconut source)
from prelude.Clay.Stylesheet import _prefixed  #6 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #6 (line in Coconut source)
from prelude.Clay.Time import _time  #7 (line in Coconut source)
from prelude.Clay.Time import Time  #7 (line in Coconut source)
from prelude.Clay.Transition import TimingFunction  #8 (line in Coconut source)


@_coconut_tco  #11 (line in Coconut source)
def animation(  #11 (line in Coconut source)
    p: _coconut.typing.Union[AnimationName, str],  #12 (line in Coconut source)
    de: _coconut.typing.Union[Time, Number],  #13 (line in Coconut source)
    f: TimingFunction,  #14 (line in Coconut source)
    du: _coconut.typing.Union[Time, Number],  #15 (line in Coconut source)
    i: IterationCount,  #16 (line in Coconut source)
    di: AnimationDirection,  #17 (line in Coconut source)
    fm: FillMode  #18 (line in Coconut source)
    ) -> Css:  #19 (line in Coconut source)
    """
    animation :: AnimationName -> Time -> TimingFunction -> Time -> IterationCount -> AnimationDirection -> FillMode -> Css
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("animation", p, _time(de), f, _time(du), i, di, fm)  #23 (line in Coconut source)


#: animationDelay :: Time -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(animation)  #11 (line in Coconut source)


animationDelay: _coconut.typing.Callable[[_coconut.typing.Union[Time, Number]], Css] = _coconut_base_compose(_time, (_coconut_partial(_prefixed, "animation-delay"), 0, False))  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)

#: animationDelays :: [Time] -> Css
animationDelays: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Union[Time, Number])]], Css] = lambda xs: _prefixed(  #30 (line in Coconut source)
    "animation-delay", [_time(x) for x in xs])  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


class AnimationDirection(Value):  #35 (line in Coconut source)
    """
    newtype AnimationDirection = AnimationDirection Value
    -- it can be normal too
    """  #39 (line in Coconut source)


#: animationDirection :: AnimationDirection -> Css
animationDirection: _coconut.typing.Callable[[AnimationDirection], Css] = _coconut_partial(_prefixed, "animation-direction")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: animationDirections :: [AnimationDirection] -> Css
animationDirections: _coconut.typing.Callable[[_coconut.typing.Sequence[AnimationDirection]], Css] = lambda xs: _prefixed(  #46 (line in Coconut source)
    "animation-direction", list(xs))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)

#: alternate, reverse, alternateReverse :: AnimationDirection
alternate: AnimationDirection = AnimationDirection("alternate")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
reverse: AnimationDirection = AnimationDirection("reverse")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
alternateReverse: AnimationDirection = AnimationDirection("alternate-reverse")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)

#: animationDuration :: Time -> Css
animationDuration: _coconut.typing.Callable[[_coconut.typing.Union[Time, Number]], Css] = _coconut_base_compose(_time, (_coconut_partial(_prefixed, "animation-duration"), 0, False))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)

#: animationDurations :: [Time] -> Css
animationDurations: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Union[Time, Number])]], Css] = lambda xs: _prefixed(  #59 (line in Coconut source)
    "animation-duration", [_time(x) for x in xs])  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


class IterationCount(Value):  #64 (line in Coconut source)
    """
    newtype IterationCount = IterationCount Value
    -- it can be normal too
    """  #68 (line in Coconut source)


#: animationIterationCount :: IterationCount -> Css
animationIterationCount: _coconut.typing.Callable[[IterationCount], Css] = _coconut_partial(_prefixed, "animation-iteration-count")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)

#: animationIterationCounts :: [IterationCount] -> Css
animationIterationCounts: _coconut.typing.Callable[[_coconut.typing.Sequence[IterationCount]], Css] = lambda xs: _prefixed(  #75 (line in Coconut source)
    "animation-iteration-count", list(xs))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: infinite :: IterationCount
infinite: IterationCount = IterationCount("infinite")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


class AnimationName(Value):  #83 (line in Coconut source)
    """
    newtype AnimationName = AnimationName Value
    -- it can be a str, initial, inherit, unset too
    """  #87 (line in Coconut source)


#: animationName :: AnimationName -> Css
animationName: _coconut.typing.Callable[[_coconut.typing.Union[AnimationName, str]], Css] = _coconut_partial(_prefixed, "animation-name")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


class PlayState(Value):  #94 (line in Coconut source)
    """
    newtype PlayState = PlayState Value
    """  #97 (line in Coconut source)


#: animationPlayState :: PlayState -> Css
animationPlayState: _coconut.typing.Callable[[PlayState], Css] = _coconut_partial(_prefixed, "animation-play-state")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: running, paused :: PlayState
running: PlayState = PlayState("running")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
paused: PlayState = PlayState("paused")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


class FillMode(Value):  #108 (line in Coconut source)
    """
    newtype FillMode = FillMode Value
    -- it can be none too
    """  #112 (line in Coconut source)


#: animationFillMode :: FillMode -> Css
animationFillMode: _coconut.typing.Callable[[FillMode], Css] = _coconut_partial(_prefixed, "animation-fill-mode")  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: forwards, backwards :: FillMode
forwards: FillMode = FillMode("forwards")  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
backwards: FillMode = FillMode("backwards")  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: animationTimingFunction :: TimingFunction -> Css
animationTimingFunction: _coconut.typing.Callable[[TimingFunction], Css] = _coconut_partial(_prefixed, "animation-timing-function")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def animations(  #126 (line in Coconut source)
    xs:  #127 (line in Coconut source)
        _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Union[AnimationName, str],  #128 (line in Coconut source)
        _coconut.typing.Union[Time, Number],  #129 (line in Coconut source)
        TimingFunction,  #130 (line in Coconut source)
        _coconut.typing.Union[Time, Number],  #131 (line in Coconut source)
        IterationCount,  #132 (line in Coconut source)
        AnimationDirection,  #133 (line in Coconut source)
        FillMode])]  #134 (line in Coconut source)
    ) -> Css:  #136 (line in Coconut source)
    """
    animations :: [(AnimationName, Time, TimingFunction, Time, IterationCount, AnimationDirection, FillMode)] -> Css
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("animation", [  #140 (line in Coconut source)
        (name, _time(duration), timing, _time(delay), *rest)  #141 (line in Coconut source)
        for name, duration, timing, delay, *rest in xs])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animations)  #126 (line in Coconut source)


def iterationCount(n: Number) -> IterationCount:  #146 (line in Coconut source)
    """
    iterationCount :: Number -> IterationCount
    """  #149 (line in Coconut source)
    return IterationCount(cssNumberText(n))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterationCount)  #146 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "animationDelay",  #154 (line in Coconut source)
    "animationDelays",  #155 (line in Coconut source)
    "animationDirection",  #156 (line in Coconut source)
    "animationDirections",  #157 (line in Coconut source)
    "alternate",  #158 (line in Coconut source)
    "reverse",  #159 (line in Coconut source)
    "alternateReverse",  #160 (line in Coconut source)
    "animationDuration",  #161 (line in Coconut source)
    "animationDurations",  #162 (line in Coconut source)
    "animationIterationCount",  #163 (line in Coconut source)
    "animationIterationCounts",  #164 (line in Coconut source)
    "infinite",  #165 (line in Coconut source)
    "animationName",  #166 (line in Coconut source)
    "animationPlayState",  #167 (line in Coconut source)
    "running",  #168 (line in Coconut source)
    "paused",  #169 (line in Coconut source)
    "animationFillMode",  #170 (line in Coconut source)
    "forwards",  #171 (line in Coconut source)
    "backwards",  #172 (line in Coconut source)
    "animationTimingFunction",  #173 (line in Coconut source)
    "animation",  #174 (line in Coconut source)
    "AnimationDirection",  #175 (line in Coconut source)
    "IterationCount",  #176 (line in Coconut source)
    "AnimationName",  #177 (line in Coconut source)
    "PlayState",  #178 (line in Coconut source)
    "FillMode",  #179 (line in Coconut source)
    "animations",  #180 (line in Coconut source)
    "iterationCount"]  #181 (line in Coconut source)
