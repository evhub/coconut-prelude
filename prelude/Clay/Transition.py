#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x179db437

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Transition.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Transition (from the clay package): transitions between styles.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Clay.Common import none  #7 (line in Coconut source)
from prelude.Clay.Property import _call  #8 (line in Coconut source)
from prelude.Clay.Property import Number  #8 (line in Coconut source)
from prelude.Clay.Property import Value  #8 (line in Coconut source)
from prelude.Clay.Stylesheet import _prefixed  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #9 (line in Coconut source)
from prelude.Clay.Time import _time  #10 (line in Coconut source)
from prelude.Clay.Time import Time  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def transition(p: str, d: _coconut.typing.Union[Time, Number], f: TimingFunction, e: _coconut.typing.Union[Time, Number]) -> Css:  #13 (line in Coconut source)
    """
    transition :: Text -> Time -> TimingFunction -> Time -> Css
    """  #16 (line in Coconut source)
    return _coconut_tail_call_of(_prefixed)("transition", p, _time(d), f, _time(e))  #17 (line in Coconut source)


#: transitionProperty :: Text -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(transition)  #13 (line in Coconut source)


transitionProperty: _coconut.typing.Callable[[str], Css] = _coconut_partial(key, "transition-property")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


#: transitionDuration :: Time -> Css
transitionDuration: _coconut.typing.Callable[[_coconut.typing.Union[Time, Number]], Css] = _coconut_base_compose(_time, (_coconut_partial(key, "transition-duration"), 0, False))  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


class TimingFunction(Value):  #28 (line in Coconut source)
    """
    newtype TimingFunction = TimingFunction Value
    -- it can be auto too
    """  #32 (line in Coconut source)


#: ease, easeIn, easeOut, easeInOut, linear, stepStart, stepEnd, stepStop ::
#:     TimingFunction
ease: TimingFunction = TimingFunction("ease")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
easeIn: TimingFunction = TimingFunction("ease-in")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
easeOut: TimingFunction = TimingFunction("ease-out")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
easeInOut: TimingFunction = TimingFunction("ease-in-out")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
linear: TimingFunction = TimingFunction("linear")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
stepStart: TimingFunction = TimingFunction("step-start")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
stepEnd: TimingFunction = TimingFunction("step-end")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


def cubicBezier(a: Number, b: Number, c: Number, d: Number) -> TimingFunction:  #46 (line in Coconut source)
    """
    cubicBezier :: Number -> Number -> Number -> Number -> TimingFunction
    """  #49 (line in Coconut source)
    return TimingFunction(_call("cubic-bezier", a, b, c, d).unValue)  #50 (line in Coconut source)


#: transitionTimingFunction :: TimingFunction -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicBezier)  #46 (line in Coconut source)


transitionTimingFunction: _coconut.typing.Callable[[TimingFunction], Css] = _coconut_partial(key, "transition-timing-function")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


#: transitionDelay :: Time -> Css
transitionDelay: _coconut.typing.Callable[[_coconut.typing.Union[Time, Number]], Css] = _coconut_base_compose(_time, (_coconut_partial(key, "transition-delay"), 0, False))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: transitionDelays :: [Time] -> Css
transitionDelays: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Union[Time, Number])]], Css] = lambda xs: key(  #61 (line in Coconut source)
    "transition-delay", [_time(x) for x in xs])  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def transitions(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Union[Time, Number], TimingFunction, _coconut.typing.Union[Time, Number]])]) -> Css:  #66 (line in Coconut source)
    """
    transitions :: [(Text, Time, TimingFunction, Time)] -> Css
    """  #69 (line in Coconut source)
    if xs:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_prefixed)("transition", [  #70 (line in Coconut source)
            (name, _time(duration), timing, _time(delay))  #71 (line in Coconut source)
            for name, duration, timing, delay in xs])  #72 (line in Coconut source)
    return _coconut_tail_call_of(key)("transition", none)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitions)  #66 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _or_none(name: str, xs: _coconut.typing.Sequence[T.Any]) -> Css:  #76 (line in Coconut source)
    return _coconut_tail_call_of(key)(name, list(xs) if xs else none)  #76 (line in Coconut source)


#: transitionProperties :: [Text] -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_none)  #76 (line in Coconut source)


transitionProperties: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Css] = _coconut_partial(_or_none, "transition-property")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def transitionDurations(xs: _coconut.typing.Sequence[(_coconut.typing.Union[Time, Number])]) -> Css:  #83 (line in Coconut source)
    """
    transitionDurations :: [Time] -> Css
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_or_none)("transition-duration", list(map(_time, xs)))  #87 (line in Coconut source)


#: transitionTimingFunctions :: [TimingFunction] -> Css
if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitionDurations)  #83 (line in Coconut source)


transitionTimingFunctions: _coconut.typing.Callable[[_coconut.typing.Sequence[TimingFunction]], Css] = _coconut_partial(_or_none,  #91 (line in Coconut source)
    "transition-timing-function")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: stepStop :: TimingFunction
stepStop: TimingFunction = stepEnd  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


def stepsStart(n: int) -> TimingFunction:  #99 (line in Coconut source)
    """
    stepsStart :: Integer -> TimingFunction
    """  #102 (line in Coconut source)
    return TimingFunction(f"steps({n}, start)")  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepsStart)  #99 (line in Coconut source)


def stepsStop(n: int) -> TimingFunction:  #106 (line in Coconut source)
    """
    stepsStop :: Integer -> TimingFunction
    """  #109 (line in Coconut source)
    return TimingFunction(f"steps({n}, end)")  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepsStop)  #106 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "transitionProperty",  #114 (line in Coconut source)
    "transitionDuration",  #115 (line in Coconut source)
    "ease",  #116 (line in Coconut source)
    "easeIn",  #117 (line in Coconut source)
    "easeOut",  #118 (line in Coconut source)
    "easeInOut",  #119 (line in Coconut source)
    "linear",  #120 (line in Coconut source)
    "stepStart",  #121 (line in Coconut source)
    "stepEnd",  #122 (line in Coconut source)
    "transitionTimingFunction",  #123 (line in Coconut source)
    "transitionDelay",  #124 (line in Coconut source)
    "transitionDelays",  #125 (line in Coconut source)
    "transitionProperties",  #126 (line in Coconut source)
    "transitionTimingFunctions",  #127 (line in Coconut source)
    "stepStop",  #128 (line in Coconut source)
    "transition",  #129 (line in Coconut source)
    "TimingFunction",  #130 (line in Coconut source)
    "cubicBezier",  #131 (line in Coconut source)
    "transitions",  #132 (line in Coconut source)
    "transitionDurations",  #133 (line in Coconut source)
    "stepsStart",  #134 (line in Coconut source)
    "stepsStop"]  #135 (line in Coconut source)
