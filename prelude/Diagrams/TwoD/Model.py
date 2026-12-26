#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbea2cefe

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Model.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Model (the diagrams-lib package): showing what's invisible about
a diagram, to find out why it isn't where it should be.

    showOrigin(d)
    showEnvelope(d)
"""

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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #11 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #12 (line in Coconut source)
from prelude.Data.Colour import Colour  #13 (line in Coconut source)
from prelude.Data.Colour.Names import red  #14 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #15 (line in Coconut source)
from prelude.Diagrams.Attributes import lwO  #16 (line in Coconut source)
from prelude.Diagrams.Attributes import lw  #16 (line in Coconut source)
from prelude.Diagrams.Attributes import medium  #16 (line in Coconut source)
from prelude.Diagrams.Combinators import atPoints  #17 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import envelopePMay  #18 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import size  #18 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #19 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #20 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #21 (line in Coconut source)
from prelude.Diagrams.Core.Trace import appTrace  #22 (line in Coconut source)
from prelude.Diagrams.Core.Trace import getTrace  #22 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #23 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #24 (line in Coconut source)
from prelude.Diagrams.Core.Types import names  #24 (line in Coconut source)
from prelude.Diagrams.CubicSpline import cubicSpline  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fc  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lc  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Ellipse import circle  #27 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import text  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import rotateBy  #29 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #30 (line in Coconut source)
from prelude.Linear.Affine import P  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _field(name: str) -> T.Any:  #34 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #34 (line in Coconut source)
        lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #34 (line in Coconut source)


class OriginOpts(_coconut.NamedTuple("OriginOpts", [("oColor", 'Colour'), ("oScale", 'float'), ("oMinSize", 'float')])):  #39 (line in Coconut source)
    """
    data OriginOpts n = OriginOpts { _oColor :: Colour Double, _oScale, _oMinSize :: n }
    -- how large its dot is, in terms of the diagram, and at least
    """  #43 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('oColor', 'oScale', 'oMinSize')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        oColor: Colour  #39 (line in Coconut source)
        oScale: float  #39 (line in Coconut source)
        oMinSize: float  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oColor, oScale, oMinSize,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls, oColor: Colour=red, oScale: float=1 / 50, oMinSize: float=0.001):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (oColor, oScale, oMinSize))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #39 (line in Coconut source)
        _field_defaults = {"oColor": __new__.__defaults__[0], "oScale": __new__.__defaults__[1], "oMinSize": __new__.__defaults__[2]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oColor', 'oScale', 'oMinSize'))  #39 (line in Coconut source)

class EnvelopeOpts(_coconut.NamedTuple("EnvelopeOpts", [("eColor", 'Colour'), ("eLineWidth", 'Measure'), ("ePoints", 'int')])):  #46 (line in Coconut source)
    """
    data EnvelopeOpts n = EnvelopeOpts { _eColor :: Colour Double, _eLineWidth :: Measure n, _ePoints :: Int }
    """  #49 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('eColor', 'eLineWidth', 'ePoints')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        eColor: Colour  #46 (line in Coconut source)
        eLineWidth: Measure  #46 (line in Coconut source)
        ePoints: int  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eColor, eLineWidth, ePoints,) = _coconut.data_field_getters(3)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls, eColor: Colour=red, eLineWidth: Measure=medium, ePoints: int=32):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (eColor, eLineWidth, ePoints))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #46 (line in Coconut source)
        _field_defaults = {"eColor": __new__.__defaults__[0], "eLineWidth": __new__.__defaults__[1], "ePoints": __new__.__defaults__[2]}  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eColor', 'eLineWidth', 'ePoints'))  #46 (line in Coconut source)

class TraceOpts(_coconut.NamedTuple("TraceOpts", [("tColor", 'Colour'), ("tScale", 'float'), ("tMinSize", 'float'), ("tPoints", 'int')])):  #52 (line in Coconut source)
    """
    data TraceOpts n = TraceOpts { _tColor :: Colour Double, _tScale, _tMinSize :: n, _tPoints :: Int }
    """  #60 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('tColor', 'tScale', 'tMinSize', 'tPoints')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        tColor: Colour  #52 (line in Coconut source)
        tScale: float  #52 (line in Coconut source)
        tMinSize: float  #52 (line in Coconut source)
        tPoints: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tColor, tScale, tMinSize, tPoints,) = _coconut.data_field_getters(4)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    def __new__(cls,  #52 (line in Coconut source)
        tColor: Colour=red,  #53 (line in Coconut source)
        tScale: float=1 / 100,  #54 (line in Coconut source)
        tMinSize: float=0.001,  #55 (line in Coconut source)
        tPoints: int=64):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tColor, tScale, tMinSize, tPoints))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #52 (line in Coconut source)
        _field_defaults = {"tColor": __new__.__defaults__[0], "tScale": __new__.__defaults__[1], "tMinSize": __new__.__defaults__[2], "tPoints": __new__.__defaults__[3]}  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tColor', 'tScale', 'tMinSize', 'tPoints'))  #52 (line in Coconut source)

oColor = _field("oColor")  #63 (line in Coconut source)
oScale = _field("oScale")  #64 (line in Coconut source)
oMinSize = _field("oMinSize")  #65 (line in Coconut source)
eColor = _field("eColor")  #66 (line in Coconut source)
eLineWidth = _field("eLineWidth")  #67 (line in Coconut source)
ePoints = _field("ePoints")  #68 (line in Coconut source)
tColor = _field("tColor")  #69 (line in Coconut source)
tScale = _field("tScale")  #70 (line in Coconut source)
tMinSize = _field("tMinSize")  #71 (line in Coconut source)
tPoints = _field("tPoints")  #72 (line in Coconut source)


def _around(n: int) -> T.List[Vector]:  #75 (line in Coconut source)
    return [rotateBy(i / n, unitX) for i in range(n)]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _dot(colour: Colour, scale: float, least: float, d: QDiagram) -> QDiagram:  #78 (line in Coconut source)
    whole = size(d)  #79 (line in Coconut source)
    return _coconut_tail_call_of((lwO))(0,  #80 (line in Coconut source)
        (fc)(colour,  #82 (line in Coconut source)
        circle(max(whole.x * scale, whole.y * scale, least))))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #78 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def showOrigin(d: QDiagram) -> QDiagram:  #87 (line in Coconut source)
    """
    showOrigin :: QDiagram b V2 n m -> QDiagram b V2 n m
    -- with a red dot
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(showOrigin_)(OriginOpts(), d)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOrigin)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def showOrigin_(opts: OriginOpts, d: QDiagram) -> QDiagram:  #95 (line in Coconut source)
    """
    showOrigin' :: OriginOpts n -> QDiagram b V2 n m -> QDiagram b V2 n m
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(_dot(*opts, d), d)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOrigin_)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def showEnvelope(d: QDiagram) -> QDiagram:  #102 (line in Coconut source)
    """
    showEnvelope :: QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- how far it goes in every direction (which, unless it's a circle, is
    --  outside of it)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(showEnvelope_)(EnvelopeOpts(), d)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEnvelope)  #102 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def showEnvelope_(opts: EnvelopeOpts, d: QDiagram) -> QDiagram:  #111 (line in Coconut source)
    """
    showEnvelope' :: EnvelopeOpts n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(  #115 (line in Coconut source)
        ((lw)(opts.eLineWidth,  #118 (line in Coconut source)
        (lc)(opts.eColor,  #117 (line in Coconut source)
        cubicSpline(True, catMaybes((envelopePMay(v, d) for v in _around(opts.ePoints))))))),  #116 (line in Coconut source)
        d)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEnvelope_)  #111 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def showTrace(d: QDiagram) -> QDiagram:  #122 (line in Coconut source)
    """
    showTrace :: QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- where rays from the origin hit something
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(showTrace_)(TraceOpts(), d)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTrace)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def showTrace_(opts: TraceOpts, d: QDiagram) -> QDiagram:  #130 (line in Coconut source)
    """
    showTrace' :: TraceOpts n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    """  #133 (line in Coconut source)
    hits = [  #134 (line in Coconut source)
        P(v * s) for v in _around(opts.tPoints) for s in appTrace(getTrace(d), origin, v)]  #135 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(  #137 (line in Coconut source)
        atPoints(hits, [_dot(opts.tColor, opts.tScale, opts.tMinSize, d),] * len(hits)),  #138 (line in Coconut source)
        d)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTrace_)  #130 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def showLabels(d: QDiagram) -> QDiagram:  #143 (line in Coconut source)
    """
    showLabels :: QDiagram b V2 n m -> QDiagram b V2 n Any
    -- the names of its parts, where their origins are
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(reduce(  #148 (line in Coconut source)
        (_coconut_op_U3c_U3e), [  #149 (line in Coconut source)
            moveTo(p, text(" .> ".join(map(repr, name.parts))))  #151 (line in Coconut source)
            for name, places in names(d)  #152 (line in Coconut source)
            for p in places],  #153 (line in Coconut source)
        QDiagram.__mempty__()),  #155 (line in Coconut source)
        d)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLabels)  #143 (line in Coconut source)


__all__ = [  #159 (line in Coconut source)
    "showOrigin",  #160 (line in Coconut source)
    "showOrigin_",  #161 (line in Coconut source)
    "OriginOpts",  #162 (line in Coconut source)
    "oColor",  #163 (line in Coconut source)
    "oScale",  #164 (line in Coconut source)
    "oMinSize",  #165 (line in Coconut source)
    "showEnvelope",  #166 (line in Coconut source)
    "showEnvelope_",  #167 (line in Coconut source)
    "EnvelopeOpts",  #168 (line in Coconut source)
    "eColor",  #169 (line in Coconut source)
    "eLineWidth",  #170 (line in Coconut source)
    "ePoints",  #171 (line in Coconut source)
    "showTrace",  #172 (line in Coconut source)
    "showTrace_",  #173 (line in Coconut source)
    "TraceOpts",  #174 (line in Coconut source)
    "tColor",  #175 (line in Coconut source)
    "tScale",  #176 (line in Coconut source)
    "tMinSize",  #177 (line in Coconut source)
    "tPoints",  #178 (line in Coconut source)
    "showLabels"]  #179 (line in Coconut source)
