#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x825a5d82

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Axis/Floating.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Axis.Floating (the Chart package): axes for floats,
percentages, and logarithmic scales.

    layout_y_axis ..> laxis_generate |> .~(scaledAxis$(LinearAxisParams(nLabels=8), (0, 100)))
    plot(line("on a log scale", [[(x, LogValue(10 ** x)) for x in range(6)]]))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from fractions import Fraction as _Fraction  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisData  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import fromValue  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import makeAxis_  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import toValue  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Range  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Utils import isValidNumber  #23 (line in Coconut source)
from prelude.Numeric import showEFloat  #24 (line in Coconut source)
from prelude.Numeric import showFFloat  #24 (line in Coconut source)


class _Number(float):  #27 (line in Coconut source)
    """A float whose arithmetic keeps its type."""  #28 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    def __add__(self, other: float) -> T.Any:  #30 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(self) + float(other))  #30 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __radd__(self, other: float) -> T.Any:  #31 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(other) + float(self))  #31 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __sub__(self, other: float) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(self) - float(other))  #32 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __rsub__(self, other: float) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(other) - float(self))  #33 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __mul__(self, other: float) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(self) * float(other))  #34 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def __rmul__(self, other: float) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(other) * float(self))  #35 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __truediv__(self, other: float) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(float(self) / float(other))  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __rtruediv__(self, other: float) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(  #38 (line in Coconut source)
            float(other) / float(self))  #39 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __neg__(self) -> T.Any:  #42 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(-float(self))  #42 (line in Coconut source)

    @_coconut_tco  #43 (line in Coconut source)
    def __abs__(self) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(abs(float(self)))  #43 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #43 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

class Percent(_Number):  #46 (line in Coconut source)
    """
    newtype Percent = Percent {unPercent :: Double}
    -- Percent(0.5) is shown as 50%
    """  #50 (line in Coconut source)
    def __repr__(self) -> str:  #51 (line in Coconut source)
        return _shown(100 * float(self)) + "%"  #51 (line in Coconut source)


    def __str__(self) -> str:  #53 (line in Coconut source)
        return repr(self)  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __fromValue__(d: float) -> Percent:  #56 (line in Coconut source)
        return Percent(d)  #56 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #56 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

class LogValue(_Number):  #59 (line in Coconut source)
    """
    newtype LogValue = LogValue {unLogValue :: Double}
    -- a number on a logarithmic axis
    """  #63 (line in Coconut source)
    def __repr__(self) -> str:  #64 (line in Coconut source)
        return f"{float(self)!r}"  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __toValue__(self) -> float:  #66 (line in Coconut source)
        if self > 0:  #66 (line in Coconut source)
            return _coconut_tail_call_of(math.log)(self)  #66 (line in Coconut source)
        return -math.inf  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __fromValue__(d: float) -> LogValue:  #69 (line in Coconut source)
        return LogValue(math.exp(d))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __autoAxis__(xs: _coconut.typing.Sequence[LogValue]) -> AxisData[LogValue]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(autoScaledLogAxis)(  #72 (line in Coconut source)
            LogAxisParams(), xs)  #73 (line in Coconut source)


    def __barsIsNull__(self) -> bool:  #76 (line in Coconut source)
        return self == 0  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    def __barsReference__(xs: _coconut.typing.Sequence[LogValue]) -> LogValue:  #79 (line in Coconut source)
        """The power of ten that's below all of the bars."""  #80 (line in Coconut source)
        return LogValue(  #81 (line in Coconut source)
            10.0**math.floor(  #82 (line in Coconut source)
                math.log10(min((float(x) for x in xs if x > 0), default=1.0))))  #83 (line in Coconut source)


    # Labels:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

def _shown(x: float) -> str:  #91 (line in Coconut source)
    """x with as few digits as it needs, and no .0."""  #92 (line in Coconut source)
    s = showFFloat(nothing, float(x))("")  #93 (line in Coconut source)
    return s[:-2] if s.endswith(".0") else s  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #91 (line in Coconut source)


def _plain(xs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[str]:  #97 (line in Coconut source)
    largest = max(map(abs, xs), default=0)  #98 (line in Coconut source)
    return [  #99 (line in Coconut source)
        showEFloat(Just(1), float(x))("") if largest >= 1e6 or largest <= 1e-6 else str(  #100 (line in Coconut source)
            x  #101 (line in Coconut source)
        ) if (isinstance)(x, Percent) else _shown(x)  #102 (line in Coconut source)
        for x in xs]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #97 (line in Coconut source)


def _labels(xs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[str]:  #107 (line in Coconut source)
    """
    showDs :: RealFloat d => [d] -> [String]
    -- numbers that are too close to be told apart are shown as how much they
    --  are above the least of them
    """  #112 (line in Coconut source)
    shown = _plain(xs)  #113 (line in Coconut source)
    offset = min(xs, default=0)  #114 (line in Coconut source)
    return shown if all(starmap((_coconut.operator.ne), zip(shown, shown[1:]))) else [  #115 (line in Coconut source)
        f"{_plain([offset,])[0]} + {s}" for s in _plain([x - offset for x in xs])]  #116 (line in Coconut source)


# Linear axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #107 (line in Coconut source)


class LinearAxisParams(_coconut.NamedTuple("LinearAxisParams", [("labelf", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]'), ("nLabels", 'int'), ("nTicks", 'int')])):  #123 (line in Coconut source)
    """
    data LinearAxisParams a = LinearAxisParams {_la_labelf :: [a] -> [String], _la_nLabels, _la_nTicks :: Int}
    -- how to show some numbers, and about how many labels and ticks to have
    """  #131 (line in Coconut source)


    #: la_labelf :: Lens' (LinearAxisParams a) ([a] -> [String])
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('labelf', 'nLabels', 'nTicks')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        labelf: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]  #123 (line in Coconut source)
        nLabels: int  #123 (line in Coconut source)
        nTicks: int  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelf, nLabels, nTicks,) = _coconut.data_field_getters(3)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    def __new__(cls,  #123 (line in Coconut source)
        labelf: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]=_labels,  #124 (line in Coconut source)
        nLabels: int=5,  #125 (line in Coconut source)
        nTicks: int=50):  #126 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (labelf, nLabels, nTicks))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #123 (line in Coconut source)
        _field_defaults = {"labelf": __new__.__defaults__[0], "nLabels": __new__.__defaults__[1], "nTicks": __new__.__defaults__[2]}  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelf', 'nLabels', 'nTicks'))  #123 (line in Coconut source)

la_labelf: Lens = field("labelf")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
#: la_nLabels :: Lens' (LinearAxisParams a) Int
la_nLabels: Lens = field("nLabels")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
#: la_nTicks :: Lens' (LinearAxisParams a) Int
la_nTicks: Lens = field("nTicks")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def scaledAxis(  #142 (line in Coconut source)
    params: LinearAxisParams,  #143 (line in Coconut source)
    ends: (_coconut.typing.Tuple[T.Any, T.Any]),  #144 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any]  #145 (line in Coconut source)
    ) -> AxisData[T.Any]:  #146 (line in Coconut source)
    """
    scaledAxis :: RealFloat a => LinearAxisParams a -> (a, a) -> AxisFn a
    -- an axis that has at least the numbers between two of them
    """  #150 (line in Coconut source)
    lo, hi = map(float, ends)  #151 (line in Coconut source)
    like = next(iter(xs), lo)  #152 (line in Coconut source)
    exact = (  #153 (line in Coconut source)
        (0.0, 1.0) if not any((isValidNumber(x) for x in xs))  #154 (line in Coconut source)
        else (lo, hi) if lo != hi  #155 (line in Coconut source)
        else (-1.0, 1.0) if lo == 0  #156 (line in Coconut source)
        else (lo - abs(lo * 0.01), hi + abs(hi * 0.01)))  #157 (line in Coconut source)
    labels = steps(params.nLabels, exact)  #159 (line in Coconut source)
    ticks = steps(params.nTicks, (float(min(labels)), float(max(labels))))  #160 (line in Coconut source)
    def _coconut_lambda_0(values: _coconut.typing.Sequence[_Fraction]):  #161 (line in Coconut source)
        return [fromValue(like if (isinstance)(like, float) else 0.0, float(x)) for x in values]  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "_Fraction": lambda: _Fraction})  #161 (line in Coconut source)



    convert = _coconut_lambda_0  #161 (line in Coconut source)
    return _coconut_tail_call_of(makeAxis_)(  #164 (line in Coconut source)
        float,  #165 (line in Coconut source)
        _coconut_partial(fromValue, like),  #166 (line in Coconut source)
        params.labelf,  #167 (line in Coconut source)
        (convert(labels), convert(ticks), convert(labels)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaledAxis)  #142 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def autoScaledAxis(params: LinearAxisParams, xs: _coconut.typing.Sequence[T.Any]) -> AxisData[T.Any]:  #172 (line in Coconut source)
    """
    autoScaledAxis :: RealFloat a => LinearAxisParams a -> AxisFn a
    """  #175 (line in Coconut source)
    valid = [x for x in xs if isValidNumber(x)]  #176 (line in Coconut source)
    return _coconut_tail_call_of(scaledAxis)(params, (min(valid, default=0.0), max(valid, default=1.0)), valid)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoScaledAxis)  #172 (line in Coconut source)


def steps(n: float, ends: Range) -> _coconut.typing.Sequence[_Fraction]:  #180 (line in Coconut source)
    """
    steps :: RealFloat a => a -> (a, a) -> [Rational]
    -- about n round numbers, from below one number to above another
    """  #184 (line in Coconut source)
    step = _choose_step(n, ends[1] - ends[0])  #185 (line in Coconut source)
    return [  #186 (line in Coconut source)
        step * i  #187 (line in Coconut source)
        for i in range(  #188 (line in Coconut source)
            math.floor(_Fraction(ends[0]) / step),  #189 (line in Coconut source)
            math.ceil(_Fraction(ends[1]) / step) + 1)]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(steps)  #180 (line in Coconut source)


def _choose_step(n: float, delta: float) -> _Fraction:  #195 (line in Coconut source)
    power = _Fraction(10)**(math.floor(math.log10(delta / n)) if delta > 0 else 0)  #196 (line in Coconut source)
    return min([  #197 (line in Coconut source)
            power * _Fraction(k) / 100  #199 (line in Coconut source)
            for k in (10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000)],  #200 (line in Coconut source)
        key=lambda step: abs(delta / step - n))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose_step)  #195 (line in Coconut source)


def autoSteps(n: int, xs: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[float]:  #206 (line in Coconut source)
    """
    autoSteps :: Int -> [Double] -> [Double]
    -- about n round numbers around some others
    """  #210 (line in Coconut source)
    valid = [x for x in xs if isValidNumber(x)]  #211 (line in Coconut source)
    lo, hi = min(valid, default=0.0), max(valid, default=1.0)  #212 (line in Coconut source)
    return [float(x) for x in steps(n, (lo, hi) if lo != hi else (lo - 0.5, hi + 0.5))]  #213 (line in Coconut source)


# Logarithmic axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoSteps)  #206 (line in Coconut source)


class LogAxisParams(_coconut.NamedTuple("LogAxisParams", [("labelf", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]')])):  #219 (line in Coconut source)
    """
    data LogAxisParams a = LogAxisParams {_loga_labelf :: [a] -> [String]}
    """  #222 (line in Coconut source)


    #: loga_labelf :: Lens' (LogAxisParams a) ([a] -> [String])
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('labelf',)  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        labelf: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelf,) = _coconut.data_field_getters(1)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    def __new__(cls, labelf: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], _coconut.typing.Sequence[str]]=_labels):  #219 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (labelf,))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #219 (line in Coconut source)
        _field_defaults = {"labelf": __new__.__defaults__[0]}  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('labelf',))  #219 (line in Coconut source)

loga_labelf: Lens = field("labelf")  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def autoScaledLogAxis(params: LogAxisParams, xs: _coconut.typing.Sequence[T.Any]) -> AxisData[T.Any]:  #229 (line in Coconut source)
    """
    autoScaledLogAxis :: RealFloat a => LogAxisParams a -> AxisFn a
    """  #232 (line in Coconut source)
    valid = [float(x) for x in xs if isValidNumber(x) and x > 0]  #233 (line in Coconut source)
    lo, hi = min(valid, default=3.0), max(valid, default=30.0)  #234 (line in Coconut source)
    labels, ticks = _log_ticks((lo / 3, hi * 3) if lo == hi else (lo, hi))  #235 (line in Coconut source)
    convert = _coconut_base_compose(_coconut_builtin_partial(map, _coconut_base_compose(float, (LogValue, 0, False))), (list, 0, False))  #236 (line in Coconut source)
    return _coconut_tail_call_of(makeAxis_)(  #237 (line in Coconut source)
        toValue,  #238 (line in Coconut source)
        LogValue.__fromValue__,  #239 (line in Coconut source)
        params.labelf,  #240 (line in Coconut source)
        (convert(labels), convert(ticks), convert(labels)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoScaledLogAxis)  #229 (line in Coconut source)


def _power(x: float) -> _Fraction:  #245 (line in Coconut source)
    return _Fraction(10)**round(x)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #245 (line in Coconut source)


def _powers(ends: Range, digits: _coconut.typing.Sequence[_Fraction]) -> _coconut.typing.Sequence[_Fraction]:  #248 (line in Coconut source)
    """Every digit times a power of ten, for the powers of ten around some numbers."""  #249 (line in Coconut source)
    exponents = range(  #250 (line in Coconut source)
        math.floor(math.log10(ends[0])), math.ceil(math.log10(ends[1])) + 1)  #251 (line in Coconut source)
    return sorted({d * _Fraction(10)**p for p in exponents for d in digits})  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers)  #248 (line in Coconut source)


def _around(ends: Range, digits: _coconut.typing.Sequence[_Fraction]) -> _coconut.typing.Sequence[_Fraction]:  #256 (line in Coconut source)
    """Those of _powers from the last that's no more than the first end, to the first that's no less than the other."""  #257 (line in Coconut source)
    powers = _powers(ends, digits)  #258 (line in Coconut source)
    lower = max((x for x in powers if x <= ends[0]), default=powers[0])  #259 (line in Coconut source)
    upper = min((x for x in powers if x >= ends[1]), default=powers[-1])  #260 (line in Coconut source)
    return [x for x in powers if lower <= x <= upper]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #256 (line in Coconut source)


_whole: _coconut.typing.Sequence[_Fraction] = tuple(map(_Fraction, range(1, 11)))  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


def _log_ticks(ends: Range) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Fraction], _coconut.typing.Sequence[_Fraction]]):  #267 (line in Coconut source)
    """
    logTicks :: Range -> ([Rational], [Rational])
    -- the numbers that get labels, and those that get ticks
    """  #271 (line in Coconut source)
    lo, hi = ends  #272 (line in Coconut source)
    logs = (math.log10(lo), math.log10(hi))  #273 (line in Coconut source)
    span = logs[1] - logs[0]  #274 (line in Coconut source)
    digits = _coconut_base_compose(_coconut_builtin_partial(map, _Fraction), (tuple, 0, False))  #275 (line in Coconut source)
    major = (  #276 (line in Coconut source)
        sorted)((set)(  #285 (line in Coconut source)
        ([_power(float(x)) for x in steps(min(5, span), logs)] if span > 17.5  #277 (line in Coconut source)
        else [_power(float(x)) for x in steps(span / 5, logs)] if span > 12  #278 (line in Coconut source)
        else [_power(float(x)) for x in steps(span / 2, logs)] if span > 6  #279 (line in Coconut source)
        else _around(ends, digits([1, 10])) if span > 3  #280 (line in Coconut source)
        else _around(ends, digits([1, 5, 10])) if hi / lo > 20  #281 (line in Coconut source)
        else _around(ends, digits([1, 2, 4, 6, 8, 10])) if hi / lo > 6  #282 (line in Coconut source)
        else _around(ends, _whole) if hi / lo > 3  #283 (line in Coconut source)
        else steps(5, ends))))  #284 (line in Coconut source)
    first, last = float(major[0]), float(major[-1])  #286 (line in Coconut source)
    between = lambda by: [x for x in _powers((first, last), by) if major[0] <= x <= major[-1]]  #287 (line in Coconut source)
    ratio = last / first  #288 (line in Coconut source)
    minor = (  #289 (line in Coconut source)
        sorted)((set)(  #297 (line in Coconut source)
        ([_power(float(x)) for x in steps(50, (math.log10(first), math.log10(last)))]  #290 (line in Coconut source)
        if ratio > 1e50  #291 (line in Coconut source)
        else between(digits([1, 10])) if ratio > 1e6  #292 (line in Coconut source)
        else between(digits([1, 5, 10])) if ratio > 1e4  #293 (line in Coconut source)
        else between(_whole) if ratio > 6  #294 (line in Coconut source)
        else between([_Fraction(i, 5) for i in range(5, 51)]) if ratio > 3  #295 (line in Coconut source)
        else steps(50, (first, last)))))  #296 (line in Coconut source)
    return (major, minor)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_ticks)  #267 (line in Coconut source)


__all__ = [  #301 (line in Coconut source)
    "Percent",  #302 (line in Coconut source)
    "LogValue",  #303 (line in Coconut source)
    "LinearAxisParams",  #304 (line in Coconut source)
    "la_labelf",  #305 (line in Coconut source)
    "la_nLabels",  #306 (line in Coconut source)
    "la_nTicks",  #307 (line in Coconut source)
    "scaledAxis",  #308 (line in Coconut source)
    "autoScaledAxis",  #309 (line in Coconut source)
    "steps",  #310 (line in Coconut source)
    "autoSteps",  #311 (line in Coconut source)
    "LogAxisParams",  #312 (line in Coconut source)
    "loga_labelf",  #313 (line in Coconut source)
    "autoScaledLogAxis"]  #314 (line in Coconut source)
