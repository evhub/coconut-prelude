#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf43352ca

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Diagrams/Attributes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Attributes (the diagrams-lib package): what lines look like, and how
transparent things are.

    circle(1) |> lw$(thick) |> dashingG$([0.2, 0.05], 0) |> opacity$(0.5)

If an attribute is applied to something that already has it, inside or out,
the one that was applied first stays, except that opacities are multiplied.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.Control.Lens.Iso import iso  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import mapping  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import non  #13 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #14 (line in Coconut source)
from prelude.Data.Colour import Colour  #14 (line in Coconut source)
from prelude.Data.Colour import black  #14 (line in Coconut source)
from prelude.Data.Colour import darken  #14 (line in Coconut source)
from prelude.Data.Colour import opaque  #14 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB  #15 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measured  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import atLeast  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import globalM  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import local  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import normalized  #16 (line in Coconut source)
from prelude.Diagrams.Core.Measure import output  #16 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyAttr  #17 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyMAttr  #17 (line in Coconut source)
from prelude.Diagrams.Core.Style import atAttr  #17 (line in Coconut source)
from prelude.Diagrams.Core.Style import atMAttr  #17 (line in Coconut source)


class Innermost():  #20 (line in Coconut source)
    """
    An attribute whose <> is the second one, as with Haskell's Last (an
    addition of the prelude).
    """  #24 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> T.Any:  #27 (line in Coconut source)
        return other  #27 (line in Coconut source)


# line widths:


#: none, ultraThin, veryThin, thin, medium, thick, veryThick, ultraThick :: Measure n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)

none: Measure = output(0)  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
ultraThin: Measure = (atLeast)(normalized(0.0005), output(0.5))  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
veryThin: Measure = (atLeast)(normalized(0.001), output(0.5))  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
thin: Measure = (atLeast)(normalized(0.002), output(0.5))  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
medium: Measure = (atLeast)(normalized(0.004), output(0.5))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
thick: Measure = (atLeast)(normalized(0.0075), output(0.5))  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
veryThick: Measure = (atLeast)(normalized(0.01), output(0.5))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
ultraThick: Measure = (atLeast)(normalized(0.02), output(0.5))  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)

#: tiny, verySmall, small, normal, large, veryLarge, huge :: Measure n
#: -- for the size of text, or the heads of arrows
tiny: Measure = normalized(0.01)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
verySmall: Measure = normalized(0.015)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
small: Measure = normalized(0.023)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
normal: Measure = normalized(0.035)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
large: Measure = normalized(0.05)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
veryLarge: Measure = normalized(0.07)  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
huge: Measure = normalized(0.1)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


class LineWidth(_coconut.typing.NamedTuple("LineWidth", [("getLineWidth", 'float')]), Innermost):  #54 (line in Coconut source)
    """
    newtype LineWidth n = LineWidth (Last n)
    """  #57 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('getLineWidth',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        getLineWidth: float  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineWidth,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineWidth',))  #54 (line in Coconut source)

def getLineWidth(width: LineWidth) -> float:  #60 (line in Coconut source)
    """
    getLineWidth :: LineWidth n -> n
    """  #63 (line in Coconut source)
    return width.getLineWidth  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLineWidth)  #60 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def lineWidth(width: Measure, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #67 (line in Coconut source)
    """
    lineWidth :: HasStyle a => Measure n -> a -> a
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(LineWidth, width.__fmap__(LineWidth), x)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineWidth)  #67 (line in Coconut source)


lw = lineWidth  #74 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def lwG(width: float, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #77 (line in Coconut source)
    """
    lwG :: HasStyle a => n -> a -> a
    -- in units of the whole diagram
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(globalM(width), x)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwG)  #77 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def lwN(width: float, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #85 (line in Coconut source)
    """
    lwN :: HasStyle a => n -> a -> a
    -- as a share of the size of the whole diagram
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(normalized(width), x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwN)  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def lwO(width: float, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #93 (line in Coconut source)
    """
    lwO :: HasStyle a => n -> a -> a
    -- in units of the output, such as pixels
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(output(width), x)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwO)  #93 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def lwL(width: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #101 (line in Coconut source)
    """
    lwL :: HasStyle a => n -> a -> a
    -- in units that are scaled with what it's applied to
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(local(width), x)  #106 (line in Coconut source)


#: _lineWidth, _lw :: Lens' (Style v n) (Measure n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwL)  #101 (line in Coconut source)


_lineWidth = _coconut_forward_compose(iso(  #110 (line in Coconut source)
    lambda m: m.__fmap__(((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth"))), lambda m: m.__fmap__(LineWidth)),  #111 (line in Coconut source)
    non(medium.__fmap__(LineWidth)), atMAttr  #110 (line in Coconut source)
    (LineWidth))  #111 (line in Coconut source)
_lw = _lineWidth  #113 (line in Coconut source)

#: _lineWidthU :: Lens' (Style v n) (Maybe n)
_lineWidthU = _coconut_forward_compose(mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), LineWidth)), atAttr(LineWidth))  #116 (line in Coconut source)


# dashes:


class Dashing(_coconut.typing.NamedTuple("Dashing", [("lengths", 'T.Tuple[float, ...]'), ("offset", 'float')]), Innermost):  #122 (line in Coconut source)
    """
    data Dashing n = Dashing [n] n
    """  #125 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('lengths', 'offset')  #122 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        lengths: T.Tuple[float, ...]  #122 (line in Coconut source)
        offset: float  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lengths, offset,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lengths', 'offset'))  #122 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def dashing(lengths: _coconut.typing.Iterable[Measure], offset: Measure, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #128 (line in Coconut source)
    """
    dashing :: HasStyle a => [Measure n] -> Measure n -> a -> a
    -- with the lengths of lines and gaps by turns, and how far into them to start
    """  #132 (line in Coconut source)
    ms = list(lengths)  #133 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(Dashing, Measured(lambda l, g, n: Dashing(  #134 (line in Coconut source)
        tuple((m.unmeasure(l, g, n) for m in ms)), offset.unmeasure(l, g, n)))  #135 (line in Coconut source)
        , x)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashing)  #128 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def dashingG(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #139 (line in Coconut source)
    """
    dashingG :: HasStyle a => [n] -> n -> a -> a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(globalM, lengths), globalM(offset), x)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingG)  #139 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def dashingN(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #146 (line in Coconut source)
    """
    dashingN :: HasStyle a => [n] -> n -> a -> a
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(normalized, lengths), normalized(offset), x)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingN)  #146 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def dashingO(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #153 (line in Coconut source)
    """
    dashingO :: HasStyle a => [n] -> n -> a -> a
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(output, lengths), output(offset), x)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingO)  #153 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def dashingL(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #160 (line in Coconut source)
    """
    dashingL :: HasStyle a => [n] -> n -> a -> a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(local, lengths), local(offset), x)  #164 (line in Coconut source)


#: _dashing :: Lens' (Style v n) (Maybe (Measured n (Dashing n)))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingL)  #160 (line in Coconut source)


_dashing = atMAttr(Dashing)  #168 (line in Coconut source)

#: _dashingU :: Lens' (Style v n) (Maybe (Dashing n))
_dashingU = atAttr(Dashing)  #171 (line in Coconut source)


# colours:


if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def toAlphaColour(c: _coconut.typing.Union[Colour, AlphaColour]) -> AlphaColour:  #177 (line in Coconut source)
        """
    toAlphaColour :: Color c => c -> AlphaColour Double
    """  #177 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Colour, _coconut.typing.cast(Colour, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(c, _coconut_case_instance_0):  #182 (line in Coconut source)
            _coconut_case_c_0 = c  #182 (line in Coconut source)
            return opaque(_coconut_case_c_0)  #182 (line in Coconut source)
        return c  #183 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": '_coconut.typing.Union[Colour, AlphaColour]', "return": 'AlphaColour'})  #180 (line in Coconut source)
    def toAlphaColour(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """
    toAlphaColour :: Color c => c -> AlphaColour Double
    """  #177 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #177 (line in Coconut source)
        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #182 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Colour):  #182 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_0  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                c = _coconut_match_set_name_c  #182 (line in Coconut source)

                return _coconut_tail_call_of(opaque)(c)  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #183 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                c = _coconut_match_set_name_c  #183 (line in Coconut source)

                return c  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toAlphaColour:', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def alphaToColour(c: AlphaColour) -> Colour:  #186 (line in Coconut source)
    """
    alphaToColour :: AlphaColour a -> Colour a
    -- without what makes it transparent
    """  #190 (line in Coconut source)
    if c.alpha:  #191 (line in Coconut source)
        return _coconut_tail_call_of(darken)(1 / c.alpha, c.premultiplied)  #191 (line in Coconut source)
    return black  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alphaToColour)  #186 (line in Coconut source)


def colorToSRGBA(c: _coconut.typing.Union[Colour, AlphaColour]) -> (_coconut.typing.Tuple[float, float, float, float]):  #194 (line in Coconut source)
    """
    colorToSRGBA, colorToRGBA :: Color c => c -> (Double, Double, Double, Double)
    -- red, green, blue, and how opaque it is, from 0 to 1
    """  #198 (line in Coconut source)
    colour = toAlphaColour(c)  #199 (line in Coconut source)
    red, green, blue = toSRGB(alphaToColour(colour))  #200 (line in Coconut source)
    return (red, green, blue, colour.alpha)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorToSRGBA)  #194 (line in Coconut source)


colorToRGBA = colorToSRGBA  #204 (line in Coconut source)


# opacity:


class Opacity(_coconut.typing.NamedTuple("Opacity", [("getOpacity", 'float')])):  #210 (line in Coconut source)
    """
    newtype Opacity = Opacity (Product Double)
    """  #213 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('getOpacity',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        getOpacity: float  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOpacity,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    def __mappend__(self, other: Opacity) -> Opacity:  #215 (line in Coconut source)
        return Opacity(self.getOpacity * other.getOpacity)  #215 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOpacity',))  #215 (line in Coconut source)

class FillOpacity(_coconut.typing.NamedTuple("FillOpacity", [("getFillOpacity", 'float')])):  #218 (line in Coconut source)
    """
    newtype FillOpacity = FillOpacity (Product Double)
    """  #221 (line in Coconut source)

    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('getFillOpacity',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        getFillOpacity: float  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFillOpacity,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

    def __mappend__(self, other: FillOpacity) -> FillOpacity:  #223 (line in Coconut source)
        return FillOpacity(self.getFillOpacity * other.getFillOpacity)  #223 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFillOpacity',))  #223 (line in Coconut source)

class StrokeOpacity(_coconut.typing.NamedTuple("StrokeOpacity", [("getStrokeOpacity", 'float')])):  #226 (line in Coconut source)
    """
    newtype StrokeOpacity = StrokeOpacity (Product Double)
    """  #229 (line in Coconut source)

    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ('getStrokeOpacity',)  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        getStrokeOpacity: float  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getStrokeOpacity,) = _coconut.data_field_getters(1)  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)

    def __mappend__(self, other: StrokeOpacity) -> StrokeOpacity:  #231 (line in Coconut source)
        return StrokeOpacity(self.getStrokeOpacity * other.getStrokeOpacity)  #232 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getStrokeOpacity',))  #232 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def opacity(x: float, a: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #235 (line in Coconut source)
    """
    opacity :: HasStyle a => Double -> a -> a
    -- of each thing on its own, from 0 for one that's invisible to 1; see
    --  opacityGroup for a diagram as a whole
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(Opacity(x), a)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opacity)  #235 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def fillOpacity(x: float, a: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #244 (line in Coconut source)
    """
    fillOpacity :: HasStyle a => Double -> a -> a
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(FillOpacity(x), a)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillOpacity)  #244 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def strokeOpacity(x: float, a: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #251 (line in Coconut source)
    """
    strokeOpacity :: HasStyle a => Double -> a -> a
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(StrokeOpacity(x), a)  #255 (line in Coconut source)


#: _opacity, _fillOpacity, _strokeOpacity :: Lens' (Style v n) Double
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeOpacity)  #251 (line in Coconut source)


_opacity = _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), Opacity)), atAttr(Opacity))  #259 (line in Coconut source)
_fillOpacity = _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), FillOpacity)), atAttr(FillOpacity))  #260 (line in Coconut source)
_strokeOpacity = _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), StrokeOpacity)), atAttr(StrokeOpacity))  #261 (line in Coconut source)


# the ends and corners of lines:


class _coconut_union_LineCap(_coconut.union_base):  #267 (line in Coconut source)
    """
    data LineCap
    -- lines stop at their ends, or half of their width after them, with
    --  something round or straight
    """  #272 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LineCapButt], _coconut.typing.Type[LineCapRound], _coconut.typing.Type[LineCapSquare]], ...]]'  #267 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineCap]]'  #267 (line in Coconut source)
    else:  #267 (line in Coconut source)
        _coconut_union_variants = ('LineCapButt', 'LineCapRound', 'LineCapSquare')  #267 (line in Coconut source)

    def __mappend__(self: LineCap, other: LineCap) -> LineCap:  # pyright: ignore[reportGeneralTypeIssues]  #277 (line in Coconut source)
        return other  #277 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #267 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LineCap'))(_coconut_union_LineCap)  #267 (line in Coconut source)
class LineCapButt(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapButt", ()), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ()  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

class LineCapRound(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapRound", ()), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ()  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)

class LineCapSquare(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapSquare", ()), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ()  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

if TYPE_CHECKING:  #267 (line in Coconut source)
    LineCap = LineCapButt | LineCapRound | LineCapSquare  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    _coconut_union_LineCap.__union_variants__ = (LineCapButt, LineCapRound, LineCapSquare)  #267 (line in Coconut source)
    _coconut_union_LineCap.__union__ = _coconut_union_LineCap  #267 (line in Coconut source)
    LineCap = _coconut_union_LineCap  #267 (line in Coconut source)

class _coconut_union_LineJoin(_coconut.union_base):  #280 (line in Coconut source)
    """
    data LineJoin
    -- corners are sharp, round, or cut off
    """  #284 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LineJoinMiter], _coconut.typing.Type[LineJoinRound], _coconut.typing.Type[LineJoinBevel]], ...]]'  #280 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineJoin]]'  #280 (line in Coconut source)
    else:  #280 (line in Coconut source)
        _coconut_union_variants = ('LineJoinMiter', 'LineJoinRound', 'LineJoinBevel')  #280 (line in Coconut source)

    def __mappend__(self: LineJoin, other: LineJoin) -> LineJoin:  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
        return other  #289 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #280 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LineJoin'))(_coconut_union_LineJoin)  #280 (line in Coconut source)
class LineJoinMiter(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinMiter", ()), _coconut.union_variant):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ()  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)

class LineJoinRound(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinRound", ()), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

class LineJoinBevel(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinBevel", ()), _coconut.union_variant):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ()  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)

if TYPE_CHECKING:  #280 (line in Coconut source)
    LineJoin = LineJoinMiter | LineJoinRound | LineJoinBevel  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    _coconut_union_LineJoin.__union_variants__ = (LineJoinMiter, LineJoinRound, LineJoinBevel)  #280 (line in Coconut source)
    _coconut_union_LineJoin.__union__ = _coconut_union_LineJoin  #280 (line in Coconut source)
    LineJoin = _coconut_union_LineJoin  #280 (line in Coconut source)

class LineMiterLimit(_coconut.typing.NamedTuple("LineMiterLimit", [("getLineMiterLimit", 'float')]), Innermost):  #292 (line in Coconut source)
    """
    newtype LineMiterLimit = LineMiterLimit (Last Double)
    """  #295 (line in Coconut source)


# an attribute's type is where it is in a style, but these are of several


    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('getLineMiterLimit',)  #292 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #292 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #292 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        getLineMiterLimit: float  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineMiterLimit,) = _coconut.data_field_getters(1)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineMiterLimit',))  #292 (line in Coconut source)

class _Cap(_coconut.typing.NamedTuple("_Cap", [("cap", 'LineCap')]), Innermost):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('cap',)  #301 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #301 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #301 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        cap: LineCap  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cap,) = _coconut.data_field_getters(1)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cap',))  #301 (line in Coconut source)


class _Join(_coconut.typing.NamedTuple("_Join", [("join", 'LineJoin')]), Innermost):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('join',)  #304 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #304 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #304 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        join: LineJoin  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (join,) = _coconut.data_field_getters(1)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('join',))  #304 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def lineCap(cap: LineCap, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #307 (line in Coconut source)
    """
    lineCap :: HasStyle a => LineCap -> a -> a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Cap(cap), x)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineCap)  #307 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def lineJoin(join: LineJoin, x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #314 (line in Coconut source)
    """
    lineJoin :: HasStyle a => LineJoin -> a -> a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Join(join), x)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineJoin)  #314 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def lineMiterLimit(limit: float, x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #321 (line in Coconut source)
    """
    lineMiterLimit :: HasStyle a => Double -> a -> a
    -- how many times its width a corner can be long, before it's cut off
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(LineMiterLimit(limit), x)  #326 (line in Coconut source)


#: _lineCap :: Lens' (Style v n) LineCap
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineMiterLimit)  #321 (line in Coconut source)


_lineCap = _coconut_forward_compose(non(LineCapButt()), mapping(iso(((lambda _coconut_obj: _coconut_obj.cap) if TYPE_CHECKING else _coconut.operator.attrgetter("cap")), _Cap)), atAttr(_Cap))  #330 (line in Coconut source)

#: _lineJoin :: Lens' (Style v n) LineJoin
_lineJoin = _coconut_forward_compose(non(LineJoinMiter()), mapping(iso(((lambda _coconut_obj: _coconut_obj.join) if TYPE_CHECKING else _coconut.operator.attrgetter("join")), _Join)), atAttr(_Join))  #333 (line in Coconut source)

#: _lineMiterLimit :: Lens' (Style v n) Double
_lineMiterLimit = _coconut_forward_compose(non(10), mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineMiterLimit) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineMiterLimit")), LineMiterLimit)), atAttr(LineMiterLimit))  #336 (line in Coconut source)


__all__ = [  #339 (line in Coconut source)
    "Innermost",  #340 (line in Coconut source)
    "none",  #341 (line in Coconut source)
    "ultraThin",  #342 (line in Coconut source)
    "veryThin",  #343 (line in Coconut source)
    "thin",  #344 (line in Coconut source)
    "medium",  #345 (line in Coconut source)
    "thick",  #346 (line in Coconut source)
    "veryThick",  #347 (line in Coconut source)
    "ultraThick",  #348 (line in Coconut source)
    "tiny",  #349 (line in Coconut source)
    "verySmall",  #350 (line in Coconut source)
    "small",  #351 (line in Coconut source)
    "normal",  #352 (line in Coconut source)
    "large",  #353 (line in Coconut source)
    "veryLarge",  #354 (line in Coconut source)
    "huge",  #355 (line in Coconut source)
    "LineWidth",  #356 (line in Coconut source)
    "getLineWidth",  #357 (line in Coconut source)
    "lineWidth",  #358 (line in Coconut source)
    "lw",  #359 (line in Coconut source)
    "lwG",  #360 (line in Coconut source)
    "lwN",  #361 (line in Coconut source)
    "lwO",  #362 (line in Coconut source)
    "lwL",  #363 (line in Coconut source)
    "_lineWidth",  #364 (line in Coconut source)
    "_lw",  #365 (line in Coconut source)
    "_lineWidthU",  #366 (line in Coconut source)
    "Dashing",  #367 (line in Coconut source)
    "dashing",  #368 (line in Coconut source)
    "dashingG",  #369 (line in Coconut source)
    "dashingN",  #370 (line in Coconut source)
    "dashingO",  #371 (line in Coconut source)
    "dashingL",  #372 (line in Coconut source)
    "_dashing",  #373 (line in Coconut source)
    "_dashingU",  #374 (line in Coconut source)
    "toAlphaColour",  #375 (line in Coconut source)
    "alphaToColour",  #376 (line in Coconut source)
    "colorToSRGBA",  #377 (line in Coconut source)
    "colorToRGBA",  #378 (line in Coconut source)
    "Opacity",  #379 (line in Coconut source)
    "opacity",  #380 (line in Coconut source)
    "_opacity",  #381 (line in Coconut source)
    "FillOpacity",  #382 (line in Coconut source)
    "fillOpacity",  #383 (line in Coconut source)
    "_fillOpacity",  #384 (line in Coconut source)
    "StrokeOpacity",  #385 (line in Coconut source)
    "strokeOpacity",  #386 (line in Coconut source)
    "_strokeOpacity",  #387 (line in Coconut source)
    "LineCap",  #388 (line in Coconut source)
    "LineCapButt",  #389 (line in Coconut source)
    "LineCapRound",  #390 (line in Coconut source)
    "LineCapSquare",  #391 (line in Coconut source)
    "lineCap",  #392 (line in Coconut source)
    "_lineCap",  #393 (line in Coconut source)
    "LineJoin",  #394 (line in Coconut source)
    "LineJoinMiter",  #395 (line in Coconut source)
    "LineJoinRound",  #396 (line in Coconut source)
    "LineJoinBevel",  #397 (line in Coconut source)
    "lineJoin",  #398 (line in Coconut source)
    "_lineJoin",  #399 (line in Coconut source)
    "LineMiterLimit",  #400 (line in Coconut source)
    "lineMiterLimit",  #401 (line in Coconut source)
    "_lineMiterLimit"]  #402 (line in Coconut source)
