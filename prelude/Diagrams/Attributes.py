#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd3c3d18

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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
from prelude.Diagrams.Core.Style import applyAttr  #25 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyMAttr  #25 (line in Coconut source)
from prelude.Diagrams.Core.Style import atAttr  #25 (line in Coconut source)
from prelude.Diagrams.Core.Style import atMAttr  #25 (line in Coconut source)


class Innermost():  #28 (line in Coconut source)
    """
    An attribute whose <> is the second one, as with Haskell's Last (an
    addition of the prelude).
    """  #32 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> T.Any:  #35 (line in Coconut source)
        return other  #35 (line in Coconut source)


    # line widths:


    #: none, ultraThin, veryThin, thin, medium, thick, veryThick, ultraThick :: Measure n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)

none: Measure = output(0)  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
ultraThin: Measure = (atLeast)(normalized(0.0005), output(0.5))  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
veryThin: Measure = (atLeast)(normalized(0.001), output(0.5))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
thin: Measure = (atLeast)(normalized(0.002), output(0.5))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
medium: Measure = (atLeast)(normalized(0.004), output(0.5))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
thick: Measure = (atLeast)(normalized(0.0075), output(0.5))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
veryThick: Measure = (atLeast)(normalized(0.01), output(0.5))  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
ultraThick: Measure = (atLeast)(normalized(0.02), output(0.5))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: tiny, verySmall, small, normal, large, veryLarge, huge :: Measure n
#: -- for the size of text, or the heads of arrows
tiny: Measure = normalized(0.01)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
verySmall: Measure = normalized(0.015)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
small: Measure = normalized(0.023)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
normal: Measure = normalized(0.035)  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
large: Measure = normalized(0.05)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
veryLarge: Measure = normalized(0.07)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
huge: Measure = normalized(0.1)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


class LineWidth(_coconut.NamedTuple("LineWidth", [("getLineWidth", 'float')]), Innermost):  #62 (line in Coconut source)
    """
    newtype LineWidth n = LineWidth (Last n)
    """  #65 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('getLineWidth',)  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        getLineWidth: float  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineWidth,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineWidth',))  #62 (line in Coconut source)

def getLineWidth(width: LineWidth) -> float:  #68 (line in Coconut source)
    """
    getLineWidth :: LineWidth n -> n
    """  #71 (line in Coconut source)
    return width.getLineWidth  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLineWidth)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def lineWidth(width: Measure, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #75 (line in Coconut source)
    """
    lineWidth :: HasStyle a => Measure n -> a -> a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(LineWidth, width.__fmap__(LineWidth), x)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineWidth)  #75 (line in Coconut source)


lw = lineWidth  #82 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def lwG(width: float, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #85 (line in Coconut source)
    """
    lwG :: HasStyle a => n -> a -> a
    -- in units of the whole diagram
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(globalM(width), x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwG)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def lwN(width: float, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #93 (line in Coconut source)
    """
    lwN :: HasStyle a => n -> a -> a
    -- as a share of the size of the whole diagram
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(normalized(width), x)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwN)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def lwO(width: float, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #101 (line in Coconut source)
    """
    lwO :: HasStyle a => n -> a -> a
    -- in units of the output, such as pixels
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(output(width), x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwO)  #101 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def lwL(width: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #109 (line in Coconut source)
    """
    lwL :: HasStyle a => n -> a -> a
    -- in units that are scaled with what it's applied to
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(lineWidth)(local(width), x)  #114 (line in Coconut source)


#: _lineWidth, _lw :: Lens' (Style v n) (Measure n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lwL)  #109 (line in Coconut source)


_lineWidth = _coconut_forward_compose(iso(  #118 (line in Coconut source)
    lambda m: m.__fmap__(((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth"))), lambda m: m.__fmap__(LineWidth)),  #119 (line in Coconut source)
    non(medium.__fmap__(LineWidth)), atMAttr  #118 (line in Coconut source)
    (LineWidth))  #119 (line in Coconut source)
_lw = _lineWidth  #121 (line in Coconut source)

#: _lineWidthU :: Lens' (Style v n) (Maybe n)
_lineWidthU = _coconut_forward_compose(mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), LineWidth)), atAttr(LineWidth))  #124 (line in Coconut source)


# dashes:


class Dashing(_coconut.NamedTuple("Dashing", [("lengths", 'T.Tuple[float, ...]'), ("offset", 'float')]), Innermost):  #130 (line in Coconut source)
    """
    data Dashing n = Dashing [n] n
    """  #133 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('lengths', 'offset')  #130 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        lengths: T.Tuple[float, ...]  #130 (line in Coconut source)
        offset: float  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lengths, offset,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #130 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #130 (line in Coconut source)
        __iter_getitem__ = None  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lengths', 'offset'))  #130 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def dashing(lengths: _coconut.typing.Iterable[Measure], offset: Measure, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #136 (line in Coconut source)
    """
    dashing :: HasStyle a => [Measure n] -> Measure n -> a -> a
    -- with the lengths of lines and gaps by turns, and how far into them to start
    """  #140 (line in Coconut source)
    ms = list(lengths)  #141 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(Dashing, Measured(lambda l, g, n: Dashing(  #142 (line in Coconut source)
        tuple((m.unmeasure(l, g, n) for m in ms)), offset.unmeasure(l, g, n)))  #143 (line in Coconut source)
        , x)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashing)  #136 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def dashingG(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #147 (line in Coconut source)
    """
    dashingG :: HasStyle a => [n] -> n -> a -> a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(globalM, lengths), globalM(offset), x)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingG)  #147 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def dashingN(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #154 (line in Coconut source)
    """
    dashingN :: HasStyle a => [n] -> n -> a -> a
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(normalized, lengths), normalized(offset), x)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingN)  #154 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def dashingO(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #161 (line in Coconut source)
    """
    dashingO :: HasStyle a => [n] -> n -> a -> a
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(output, lengths), output(offset), x)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingO)  #161 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def dashingL(lengths: _coconut.typing.Iterable[float], offset: float, x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #168 (line in Coconut source)
    """
    dashingL :: HasStyle a => [n] -> n -> a -> a
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(dashing)(map(local, lengths), local(offset), x)  #172 (line in Coconut source)


#: _dashing :: Lens' (Style v n) (Maybe (Measured n (Dashing n)))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashingL)  #168 (line in Coconut source)


_dashing = atMAttr(Dashing)  #176 (line in Coconut source)

#: _dashingU :: Lens' (Style v n) (Maybe (Dashing n))
_dashingU = atAttr(Dashing)  #179 (line in Coconut source)


# colours:


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def toAlphaColour(c: _coconut.typing.Union[Colour, AlphaColour]) -> AlphaColour:  #185 (line in Coconut source)
        """
    toAlphaColour :: Color c => c -> AlphaColour Double
    """  #185 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Colour, _coconut.typing.cast(Colour, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(c, _coconut_case_instance_0):  #190 (line in Coconut source)
            _coconut_case_c_0 = c  #190 (line in Coconut source)
            return opaque(_coconut_case_c_0)  #190 (line in Coconut source)
        return c  #191 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": '_coconut.typing.Union[Colour, AlphaColour]', "return": 'AlphaColour'})  #185 (line in Coconut source)
    def toAlphaColour(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    toAlphaColour :: Color c => c -> AlphaColour Double
    """  #185 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_0:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #190 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Colour):  #190 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_0  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                c = _coconut_match_set_name_c  #190 (line in Coconut source)

                return _coconut_tail_call_of(opaque)(c)  #190 (line in Coconut source)

        if not _coconut_match_check_0:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #191 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                c = _coconut_match_set_name_c  #191 (line in Coconut source)

                return c  #191 (line in Coconut source)



        if _coconut_match_check_0 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toAlphaColour', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def alphaToColour(c: AlphaColour) -> Colour:  #194 (line in Coconut source)
    """
    alphaToColour :: AlphaColour a -> Colour a
    -- without what makes it transparent
    """  #198 (line in Coconut source)
    if c.alpha:  #199 (line in Coconut source)
        return _coconut_tail_call_of(darken)(1 / c.alpha, c.premultiplied)  #199 (line in Coconut source)
    return black  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alphaToColour)  #194 (line in Coconut source)


def colorToSRGBA(c: _coconut.typing.Union[Colour, AlphaColour]) -> (_coconut.typing.Tuple[float, float, float, float]):  #202 (line in Coconut source)
    """
    colorToSRGBA, colorToRGBA :: Color c => c -> (Double, Double, Double, Double)
    -- red, green, blue, and how opaque it is, from 0 to 1
    """  #206 (line in Coconut source)
    colour = toAlphaColour(c)  #207 (line in Coconut source)
    red, green, blue = toSRGB(alphaToColour(colour))  #208 (line in Coconut source)
    return (red, green, blue, colour.alpha)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorToSRGBA)  #202 (line in Coconut source)


colorToRGBA = colorToSRGBA  #212 (line in Coconut source)


# opacity:


class Opacity(_coconut.NamedTuple("Opacity", [("getOpacity", 'float')])):  #218 (line in Coconut source)
    """
    newtype Opacity = Opacity (Product Double)
    """  #221 (line in Coconut source)

    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('getOpacity',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        getOpacity: float  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOpacity,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

    def __mappend__(self, other: Opacity) -> Opacity:  #223 (line in Coconut source)
        return Opacity(  #223 (line in Coconut source)
            self.getOpacity * other.getOpacity)  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOpacity',))  #223 (line in Coconut source)

class FillOpacity(_coconut.NamedTuple("FillOpacity", [("getFillOpacity", 'float')])):  #228 (line in Coconut source)
    """
    newtype FillOpacity = FillOpacity (Product Double)
    """  #231 (line in Coconut source)

    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('getFillOpacity',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        getFillOpacity: float  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFillOpacity,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)

    def __mappend__(self, other: FillOpacity) -> FillOpacity:  #233 (line in Coconut source)
        return FillOpacity(  #233 (line in Coconut source)
            self.getFillOpacity * other.getFillOpacity)  #234 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFillOpacity',))  #233 (line in Coconut source)

class StrokeOpacity(_coconut.NamedTuple("StrokeOpacity", [("getStrokeOpacity", 'float')])):  #238 (line in Coconut source)
    """
    newtype StrokeOpacity = StrokeOpacity (Product Double)
    """  #241 (line in Coconut source)

    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('getStrokeOpacity',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        getStrokeOpacity: float  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getStrokeOpacity,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)

    def __mappend__(self, other: StrokeOpacity) -> StrokeOpacity:  #243 (line in Coconut source)
        return StrokeOpacity(self.getStrokeOpacity * other.getStrokeOpacity)  #244 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getStrokeOpacity',))  #244 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def opacity(x: float, a: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #247 (line in Coconut source)
    """
    opacity :: HasStyle a => Double -> a -> a
    -- of each thing on its own, from 0 for one that's invisible to 1; see
    --  opacityGroup for a diagram as a whole
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(Opacity(x), a)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opacity)  #247 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def fillOpacity(x: float, a: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #256 (line in Coconut source)
    """
    fillOpacity :: HasStyle a => Double -> a -> a
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(FillOpacity(x), a)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillOpacity)  #256 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def strokeOpacity(x: float, a: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #263 (line in Coconut source)
    """
    strokeOpacity :: HasStyle a => Double -> a -> a
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(StrokeOpacity(x), a)  #267 (line in Coconut source)


#: _opacity, _fillOpacity, _strokeOpacity :: Lens' (Style v n) Double
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeOpacity)  #263 (line in Coconut source)


_opacity = _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), Opacity)), atAttr(Opacity))  #271 (line in Coconut source)
_fillOpacity = (  #272 (line in Coconut source)
    _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), FillOpacity)), atAttr(FillOpacity)))  #273 (line in Coconut source)
_strokeOpacity = (  #275 (line in Coconut source)
    _coconut_forward_compose(non(1), mapping(iso(((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), StrokeOpacity)), atAttr(StrokeOpacity)))  #276 (line in Coconut source)


# the ends and corners of lines:


class _coconut_union_LineCap(_coconut.union_base):  #283 (line in Coconut source)
    """
    data LineCap
    -- lines stop at their ends, or half of their width after them, with
    --  something round or straight
    """  #288 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    if TYPE_CHECKING:  #283 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LineCapButt], _coconut.typing.Type[LineCapRound], _coconut.typing.Type[LineCapSquare]], ...]]'  #283 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineCap]]'  #283 (line in Coconut source)
    else:  #283 (line in Coconut source)
        _coconut_union_variants = ('LineCapButt', 'LineCapRound', 'LineCapSquare')  #283 (line in Coconut source)

    def __mappend__(self: LineCap, other: LineCap) -> LineCap:  # pyright: ignore[reportGeneralTypeIssues]  #293 (line in Coconut source)
        return other  #293 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #283 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LineCap = _coconut.class_named(_coconut_py_str('LineCap'))(_coconut_union_LineCap)  #283 (line in Coconut source)
class LineCapButt(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapButt", ()), _coconut.union_variant):  #289 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ()  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)

class LineCapRound(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapRound", ()), _coconut.union_variant):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ()  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)

class LineCapSquare(_coconut_union_LineCap, _coconut.collections.namedtuple("LineCapSquare", ()), _coconut.union_variant):  #291 (line in Coconut source)
    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ()  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)

if TYPE_CHECKING:  #283 (line in Coconut source)
    LineCap: _coconut.typing.TypeAlias = LineCapButt | LineCapRound | LineCapSquare  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    _coconut_union_LineCap.__union_variants__ = (LineCapButt, LineCapRound, LineCapSquare)  #283 (line in Coconut source)
    _coconut_union_LineCap.__union__ = _coconut_union_LineCap  #283 (line in Coconut source)
    LineCap = _coconut_union_LineCap  #283 (line in Coconut source)

class _coconut_union_LineJoin(_coconut.union_base):  #296 (line in Coconut source)
    """
    data LineJoin
    -- corners are sharp, round, or cut off
    """  #300 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LineJoinMiter], _coconut.typing.Type[LineJoinRound], _coconut.typing.Type[LineJoinBevel]], ...]]'  #296 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LineJoin]]'  #296 (line in Coconut source)
    else:  #296 (line in Coconut source)
        _coconut_union_variants = ('LineJoinMiter', 'LineJoinRound', 'LineJoinBevel')  #296 (line in Coconut source)

    def __mappend__(self: LineJoin, other: LineJoin) -> LineJoin:  # pyright: ignore[reportGeneralTypeIssues]  #305 (line in Coconut source)
        return other  #305 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #296 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LineJoin = _coconut.class_named(_coconut_py_str('LineJoin'))(_coconut_union_LineJoin)  #296 (line in Coconut source)
class LineJoinMiter(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinMiter", ()), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ()  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)

class LineJoinRound(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinRound", ()), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

class LineJoinBevel(_coconut_union_LineJoin, _coconut.collections.namedtuple("LineJoinBevel", ()), _coconut.union_variant):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ()  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)

if TYPE_CHECKING:  #296 (line in Coconut source)
    LineJoin: _coconut.typing.TypeAlias = LineJoinMiter | LineJoinRound | LineJoinBevel  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    _coconut_union_LineJoin.__union_variants__ = (LineJoinMiter, LineJoinRound, LineJoinBevel)  #296 (line in Coconut source)
    _coconut_union_LineJoin.__union__ = _coconut_union_LineJoin  #296 (line in Coconut source)
    LineJoin = _coconut_union_LineJoin  #296 (line in Coconut source)

class LineMiterLimit(_coconut.NamedTuple("LineMiterLimit", [("getLineMiterLimit", 'float')]), Innermost):  #308 (line in Coconut source)
    """
    newtype LineMiterLimit = LineMiterLimit (Last Double)
    """  #311 (line in Coconut source)


    # an attribute's type is where it is in a style, but these are of several


    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('getLineMiterLimit',)  #308 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        getLineMiterLimit: float  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLineMiterLimit,) = _coconut.data_field_getters(1)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #308 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #308 (line in Coconut source)
        __iter_getitem__ = None  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLineMiterLimit',))  #308 (line in Coconut source)

class _Cap(_coconut.NamedTuple("_Cap", [("cap", 'LineCap')]), Innermost):  #317 (line in Coconut source)
    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('cap',)  #317 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        cap: LineCap  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cap,) = _coconut.data_field_getters(1)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #317 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #317 (line in Coconut source)
        __iter_getitem__ = None  #317 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cap',))  #317 (line in Coconut source)


class _Join(_coconut.NamedTuple("_Join", [("join", 'LineJoin')]), Innermost):  #320 (line in Coconut source)
    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ('join',)  #320 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #320 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #320 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        join: LineJoin  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (join,) = _coconut.data_field_getters(1)  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #320 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #320 (line in Coconut source)
        __iter_getitem__ = None  #320 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('join',))  #320 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def lineCap(cap: LineCap, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #323 (line in Coconut source)
    """
    lineCap :: HasStyle a => LineCap -> a -> a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Cap(cap), x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineCap)  #323 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def lineJoin(join: LineJoin, x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #330 (line in Coconut source)
    """
    lineJoin :: HasStyle a => LineJoin -> a -> a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Join(join), x)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineJoin)  #330 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def lineMiterLimit(limit: float, x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #337 (line in Coconut source)
    """
    lineMiterLimit :: HasStyle a => Double -> a -> a
    -- how many times its width a corner can be long, before it's cut off
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(LineMiterLimit(limit), x)  #342 (line in Coconut source)


#: _lineCap :: Lens' (Style v n) LineCap
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineMiterLimit)  #337 (line in Coconut source)


_lineCap = _coconut_forward_compose(non(LineCapButt()), mapping(iso(((lambda _coconut_obj: _coconut_obj.cap) if TYPE_CHECKING else _coconut.operator.attrgetter("cap")), _Cap)), atAttr(_Cap))  #346 (line in Coconut source)

#: _lineJoin :: Lens' (Style v n) LineJoin
_lineJoin = _coconut_forward_compose(non(LineJoinMiter()), mapping(iso(((lambda _coconut_obj: _coconut_obj.join) if TYPE_CHECKING else _coconut.operator.attrgetter("join")), _Join)), atAttr(_Join))  #349 (line in Coconut source)

#: _lineMiterLimit :: Lens' (Style v n) Double
_lineMiterLimit = (  #352 (line in Coconut source)
    _coconut_forward_compose(non(10), mapping(iso(((lambda _coconut_obj: _coconut_obj.getLineMiterLimit) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineMiterLimit")), LineMiterLimit)), atAttr(LineMiterLimit)))  #353 (line in Coconut source)


__all__ = [  #357 (line in Coconut source)
    "Innermost",  #358 (line in Coconut source)
    "none",  #359 (line in Coconut source)
    "ultraThin",  #360 (line in Coconut source)
    "veryThin",  #361 (line in Coconut source)
    "thin",  #362 (line in Coconut source)
    "medium",  #363 (line in Coconut source)
    "thick",  #364 (line in Coconut source)
    "veryThick",  #365 (line in Coconut source)
    "ultraThick",  #366 (line in Coconut source)
    "tiny",  #367 (line in Coconut source)
    "verySmall",  #368 (line in Coconut source)
    "small",  #369 (line in Coconut source)
    "normal",  #370 (line in Coconut source)
    "large",  #371 (line in Coconut source)
    "veryLarge",  #372 (line in Coconut source)
    "huge",  #373 (line in Coconut source)
    "LineWidth",  #374 (line in Coconut source)
    "getLineWidth",  #375 (line in Coconut source)
    "lineWidth",  #376 (line in Coconut source)
    "lw",  #377 (line in Coconut source)
    "lwG",  #378 (line in Coconut source)
    "lwN",  #379 (line in Coconut source)
    "lwO",  #380 (line in Coconut source)
    "lwL",  #381 (line in Coconut source)
    "_lineWidth",  #382 (line in Coconut source)
    "_lw",  #383 (line in Coconut source)
    "_lineWidthU",  #384 (line in Coconut source)
    "Dashing",  #385 (line in Coconut source)
    "dashing",  #386 (line in Coconut source)
    "dashingG",  #387 (line in Coconut source)
    "dashingN",  #388 (line in Coconut source)
    "dashingO",  #389 (line in Coconut source)
    "dashingL",  #390 (line in Coconut source)
    "_dashing",  #391 (line in Coconut source)
    "_dashingU",  #392 (line in Coconut source)
    "toAlphaColour",  #393 (line in Coconut source)
    "alphaToColour",  #394 (line in Coconut source)
    "colorToSRGBA",  #395 (line in Coconut source)
    "colorToRGBA",  #396 (line in Coconut source)
    "Opacity",  #397 (line in Coconut source)
    "opacity",  #398 (line in Coconut source)
    "_opacity",  #399 (line in Coconut source)
    "FillOpacity",  #400 (line in Coconut source)
    "fillOpacity",  #401 (line in Coconut source)
    "_fillOpacity",  #402 (line in Coconut source)
    "StrokeOpacity",  #403 (line in Coconut source)
    "strokeOpacity",  #404 (line in Coconut source)
    "_strokeOpacity",  #405 (line in Coconut source)
    "LineCap",  #406 (line in Coconut source)
    "LineCapButt",  #407 (line in Coconut source)
    "LineCapRound",  #408 (line in Coconut source)
    "LineCapSquare",  #409 (line in Coconut source)
    "lineCap",  #410 (line in Coconut source)
    "_lineCap",  #411 (line in Coconut source)
    "LineJoin",  #412 (line in Coconut source)
    "LineJoinMiter",  #413 (line in Coconut source)
    "LineJoinRound",  #414 (line in Coconut source)
    "LineJoinBevel",  #415 (line in Coconut source)
    "lineJoin",  #416 (line in Coconut source)
    "_lineJoin",  #417 (line in Coconut source)
    "LineMiterLimit",  #418 (line in Coconut source)
    "lineMiterLimit",  #419 (line in Coconut source)
    "_lineMiterLimit"]  #420 (line in Coconut source)
