#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9bebe85

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Text (the diagrams-lib package): text, whose size is a Measure,
like the width of a line.

    text("Hello") |> fontSizeL$(2) |> font$("serif") |> bold

Text takes up no room, since how large it is depends on the font that it's
shown with; if it should, put it on something that does:
text("Hello") <> rect(8, 1).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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




from prelude.Control.Lens.Iso import anon  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import mapping  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import non  #13 (line in Coconut source)
from prelude.Data.Colour import black  #14 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Commit  #15 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend  #15 (line in Coconut source)
from prelude.Data.Monoid.Recommend import Recommend_  #15 (line in Coconut source)
from prelude.Data.Monoid.Recommend import getRecommend  #15 (line in Coconut source)
from prelude.Diagrams.Attributes import Innermost  #16 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import pointEnvelope  #17 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measure  #18 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measured  #18 (line in Coconut source)
from prelude.Diagrams.Core.Measure import globalM  #18 (line in Coconut source)
from prelude.Diagrams.Core.Measure import local  #18 (line in Coconut source)
from prelude.Diagrams.Core.Measure import normalized  #18 (line in Coconut source)
from prelude.Diagrams.Core.Measure import output  #18 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #19 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyAttr  #20 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyMAttr  #20 (line in Coconut source)
from prelude.Diagrams.Core.Style import atAttr  #20 (line in Coconut source)
from prelude.Diagrams.Core.Style import atMAttr  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  #21 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #22 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #22 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import recommendFillColor  #23 (line in Coconut source)


class _coconut_union_TextAlignment(_coconut.union_base):  #26 (line in Coconut source)
    """
    data TextAlignment n
    -- if the origin is at the start of its baseline, or somewhere in the box
    --  around it, from 0 for the left or the bottom to 1
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BaselineText], _coconut.typing.Type[BoxAlignedText]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextAlignment]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('BaselineText', 'BoxAlignedText')  #26 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TextAlignment'))(_coconut_union_TextAlignment)  #26 (line in Coconut source)
class BaselineText(_coconut_union_TextAlignment, _coconut.collections.namedtuple("BaselineText", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class BoxAlignedText(_coconut_union_TextAlignment, _coconut.typing.NamedTuple("BoxAlignedText", [("x", 'float'), ("y", 'float')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('x', 'y')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        x: float  #33 (line in Coconut source)
        y: float  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #33 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    TextAlignment = BaselineText | BoxAlignedText  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_TextAlignment.__union_variants__ = (BaselineText, BoxAlignedText)  #26 (line in Coconut source)
    _coconut_union_TextAlignment.__union__ = _coconut_union_TextAlignment  #26 (line in Coconut source)
    TextAlignment = _coconut_union_TextAlignment  #26 (line in Coconut source)

class Text(_coconut.typing.NamedTuple("Text", [("transformation", 'Transformation'), ("alignment", 'TextAlignment'), ("content", 'str')])):  #36 (line in Coconut source)
    """
    data Text n = Text (T2 n) (TextAlignment n) String
    """  #39 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('transformation', 'alignment', 'content')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        transformation: Transformation  #36 (line in Coconut source)
        alignment: TextAlignment  #36 (line in Coconut source)
        content: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (transformation, alignment, content,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Text:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #41 (line in Coconut source)
            transformation=t.__mappend__(self.transformation).__mappend__(scaling(1 / avgScale(t))))  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('transformation', 'alignment', 'content'))  #41 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def mkText(alignment: TextAlignment, s: str) -> QDiagram:  #47 (line in Coconut source)
    """
    mkText :: TextAlignment n -> String -> QDiagram b V2 n Any
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of((recommendFillColor))(black,  #51 (line in Coconut source)
        (recommendFontSize)(local(1),  #53 (line in Coconut source)
        mkText_(alignment, s)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkText)  #47 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def mkText_(alignment: TextAlignment, s: str) -> QDiagram:  #58 (line in Coconut source)
    """
    mkText' :: TextAlignment n -> String -> QDiagram b V2 n Any
    -- without a size or a colour
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(Text(identity, alignment, s), pointEnvelope(origin))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkText_)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def text(s: str) -> QDiagram:  #66 (line in Coconut source)
    """
    text :: String -> QDiagram b V2 n Any
    -- with the origin in its middle, 1 high unless there's a fontSize
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(alignedText)(0.5, 0.5, s)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def topLeftText(s: str) -> QDiagram:  #74 (line in Coconut source)
    """
    topLeftText :: String -> QDiagram b V2 n Any
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(alignedText)(0, 1, s)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topLeftText)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def alignedText(w: float, h: float, s: str) -> QDiagram:  #81 (line in Coconut source)
    """
    alignedText :: n -> n -> String -> QDiagram b V2 n Any
    -- with the origin somewhere from 0 for the left or the bottom to 1
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(mkText)(BoxAlignedText(w, h), s)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignedText)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def baselineText(s: str) -> QDiagram:  #89 (line in Coconut source)
    """
    baselineText :: String -> QDiagram b V2 n Any
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(mkText)(BaselineText(), s)  #93 (line in Coconut source)


# fonts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baselineText)  #89 (line in Coconut source)


class Font(_coconut.typing.NamedTuple("Font", [("getFont", 'str')]), Innermost):  #99 (line in Coconut source)
    """
    newtype Font = Font (Last String)
    """  #102 (line in Coconut source)


#: _Font :: Iso' Font String
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('getFont',)  #99 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        getFont: str  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFont,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFont',))  #99 (line in Coconut source)

_Font = iso(((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), Font)  #106 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def font(name: str, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #109 (line in Coconut source)
    """
    font :: HasStyle a => String -> a -> a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(Font(name), x)  #113 (line in Coconut source)


#: _font :: Lens' (Style v n) (Maybe String)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(font)  #109 (line in Coconut source)


_font = _coconut_forward_compose(mapping(_Font), atAttr(Font))  #117 (line in Coconut source)


# sizes:


class FontSize(_coconut.typing.NamedTuple("FontSize", [("size", 'Recommend_[float]')])):  #123 (line in Coconut source)
    """
    newtype FontSize n = FontSize (Recommend (Last n))
    """  #126 (line in Coconut source)

    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('size',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        size: Recommend_[float]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

    def __mappend__(self, other: FontSize) -> FontSize:  #128 (line in Coconut source)
        return self if (isinstance)(self.size, Commit) and (isinstance)(other.size, Recommend) else other  #129 (line in Coconut source)


#: _FontSize :: Iso' (FontSize n) (Recommend n)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #129 (line in Coconut source)

_FontSize = iso(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), FontSize)  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def getFontSize(size: FontSize) -> float:  #136 (line in Coconut source)
    """
    getFontSize :: FontSize n -> n
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(getRecommend)(size.size)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFontSize)  #136 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def fontSize(size: Measure, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #143 (line in Coconut source)
    """
    fontSize :: HasStyle a => Measure n -> a -> a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size.__fmap__(lambda n: FontSize(Commit(n))), x)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSize)  #143 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def recommendFontSize(size: Measure, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #150 (line in Coconut source)
    """
    recommendFontSize :: HasStyle a => Measure n -> a -> a
    -- which any other size takes the place of
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size.__fmap__(lambda n: FontSize(Recommend(n))), x)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recommendFontSize)  #150 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def fontSizeG(size: float, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #158 (line in Coconut source)
    """
    fontSizeG :: HasStyle a => n -> a -> a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(globalM(size), x)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeG)  #158 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def fontSizeN(size: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #165 (line in Coconut source)
    """
    fontSizeN :: HasStyle a => n -> a -> a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(normalized(size), x)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeN)  #165 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def fontSizeO(size: float, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #172 (line in Coconut source)
    """
    fontSizeO :: HasStyle a => n -> a -> a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(output(size), x)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeO)  #172 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def fontSizeL(size: float, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #179 (line in Coconut source)
    """
    fontSizeL :: HasStyle a => n -> a -> a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(local(size), x)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeL)  #179 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def fontSizeM(size: Measured[FontSize], x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #186 (line in Coconut source)
    """
    fontSizeM :: HasStyle a => FontSizeM n -> a -> a
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size, x)  #190 (line in Coconut source)


#: _fontSizeR :: Lens' (Style v n) (Measured n (Recommend n))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeM)  #186 (line in Coconut source)


_fontSizeR = _coconut_forward_compose(anon(local(1).__fmap__(Recommend), lambda _: False), mapping(mapping(_FontSize)), atMAttr(FontSize))  #194 (line in Coconut source)

#: _fontSize :: Lens' (Style v n) (Measure n)
_fontSize = _coconut_forward_compose(mapping(iso(getRecommend, Commit)), _fontSizeR)  #197 (line in Coconut source)

#: _fontSizeU :: Lens' (Style v n) (Maybe n)
_fontSizeU = _coconut_forward_compose(mapping(iso(getRecommend, Commit)), mapping(_FontSize), atAttr(FontSize))  #200 (line in Coconut source)


# slants and weights:


class _coconut_union_FontSlant(_coconut.union_base):  #206 (line in Coconut source)
    """
    data FontSlant
    """  #209 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FontSlantNormal], _coconut.typing.Type[FontSlantItalic], _coconut.typing.Type[FontSlantOblique]], ...]]'  #206 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FontSlant]]'  #206 (line in Coconut source)
    else:  #206 (line in Coconut source)
        _coconut_union_variants = ('FontSlantNormal', 'FontSlantItalic', 'FontSlantOblique')  #206 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FontSlant'))(_coconut_union_FontSlant)  #206 (line in Coconut source)
class FontSlantNormal(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantNormal", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

class FontSlantItalic(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantItalic", ()), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ()  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)

class FontSlantOblique(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantOblique", ()), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ()  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)



if TYPE_CHECKING:  #206 (line in Coconut source)
    FontSlant = FontSlantNormal | FontSlantItalic | FontSlantOblique  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    _coconut_union_FontSlant.__union_variants__ = (FontSlantNormal, FontSlantItalic, FontSlantOblique)  #206 (line in Coconut source)
    _coconut_union_FontSlant.__union__ = _coconut_union_FontSlant  #206 (line in Coconut source)
    FontSlant = _coconut_union_FontSlant  #206 (line in Coconut source)

class _Slant(_coconut.typing.NamedTuple("_Slant", [("slant", 'FontSlant')]), Innermost):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('slant',)  #215 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        slant: FontSlant  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slant,) = _coconut.data_field_getters(1)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slant',))  #215 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def fontSlant(slant: FontSlant, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #218 (line in Coconut source)
    """
    fontSlant :: HasStyle a => FontSlant -> a -> a
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Slant(slant), x)  #222 (line in Coconut source)


#: _fontSlant :: Lens' (Style v n) FontSlant
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSlant)  #218 (line in Coconut source)


_fontSlant = _coconut_forward_compose(non(FontSlantNormal()), mapping(iso(((lambda _coconut_obj: _coconut_obj.slant) if TYPE_CHECKING else _coconut.operator.attrgetter("slant")), _Slant)), atAttr(_Slant))  #226 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def italic(x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #229 (line in Coconut source)
    """
    italic :: HasStyle a => a -> a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(fontSlant)(FontSlantItalic(), x)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(italic)  #229 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def oblique(x: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #236 (line in Coconut source)
    """
    oblique :: HasStyle a => a -> a
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(fontSlant)(FontSlantOblique(), x)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oblique)  #236 (line in Coconut source)


class _coconut_union_FontWeight(_coconut.union_base):  #243 (line in Coconut source)
    """
    data FontWeight
    """  #246 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FontWeightNormal], _coconut.typing.Type[FontWeightBold], _coconut.typing.Type[FontWeightBolder], _coconut.typing.Type[FontWeightLighter], _coconut.typing.Type[FontWeightThin], _coconut.typing.Type[FontWeightUltraLight], _coconut.typing.Type[FontWeightLight], _coconut.typing.Type[FontWeightMedium], _coconut.typing.Type[FontWeightSemiBold], _coconut.typing.Type[FontWeightUltraBold], _coconut.typing.Type[FontWeightHeavy]], ...]]'  #243 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FontWeight]]'  #243 (line in Coconut source)
    else:  #243 (line in Coconut source)
        _coconut_union_variants = ('FontWeightNormal', 'FontWeightBold', 'FontWeightBolder', 'FontWeightLighter', 'FontWeightThin', 'FontWeightUltraLight', 'FontWeightLight', 'FontWeightMedium', 'FontWeightSemiBold', 'FontWeightUltraBold', 'FontWeightHeavy')  #243 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FontWeight'))(_coconut_union_FontWeight)  #243 (line in Coconut source)
class FontWeightNormal(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightNormal", ()), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ()  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)

class FontWeightBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightBold", ()), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ()  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

class FontWeightBolder(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightBolder", ()), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ()  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

class FontWeightLighter(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightLighter", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

class FontWeightThin(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightThin", ()), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ()  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

class FontWeightUltraLight(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightUltraLight", ()), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ()  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)

class FontWeightLight(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightLight", ()), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ()  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

class FontWeightMedium(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightMedium", ()), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ()  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

class FontWeightSemiBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightSemiBold", ()), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ()  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)

class FontWeightUltraBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightUltraBold", ()), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ()  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)

class FontWeightHeavy(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightHeavy", ()), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ()  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)



if TYPE_CHECKING:  #243 (line in Coconut source)
    FontWeight = FontWeightNormal | FontWeightBold | FontWeightBolder | FontWeightLighter | FontWeightThin | FontWeightUltraLight | FontWeightLight | FontWeightMedium | FontWeightSemiBold | FontWeightUltraBold | FontWeightHeavy  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    _coconut_union_FontWeight.__union_variants__ = (FontWeightNormal, FontWeightBold, FontWeightBolder, FontWeightLighter, FontWeightThin, FontWeightUltraLight, FontWeightLight, FontWeightMedium, FontWeightSemiBold, FontWeightUltraBold, FontWeightHeavy)  #243 (line in Coconut source)
    _coconut_union_FontWeight.__union__ = _coconut_union_FontWeight  #243 (line in Coconut source)
    FontWeight = _coconut_union_FontWeight  #243 (line in Coconut source)

class _Weight(_coconut.typing.NamedTuple("_Weight", [("weight", 'FontWeight')]), Innermost):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('weight',)  #260 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        weight: FontWeight  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weight,) = _coconut.data_field_getters(1)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weight',))  #260 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def fontWeight(weight: FontWeight, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #263 (line in Coconut source)
    """
    fontWeight :: HasStyle a => FontWeight -> a -> a
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Weight(weight), x)  #267 (line in Coconut source)


#: _fontWeight :: Lens' (Style v n) FontWeight
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontWeight)  #263 (line in Coconut source)


_fontWeight = _coconut_forward_compose(non(FontWeightNormal()), mapping(iso(((lambda _coconut_obj: _coconut_obj.weight) if TYPE_CHECKING else _coconut.operator.attrgetter("weight")), _Weight)), atAttr(_Weight))  #271 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def bold(x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #274 (line in Coconut source)
    """
    bold :: HasStyle a => a -> a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightBold(), x)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bold)  #274 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def bolder(x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #281 (line in Coconut source)
    """
    bolder :: HasStyle a => a -> a
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightBolder(), x)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bolder)  #281 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def lighter(x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #288 (line in Coconut source)
    """
    lighter :: HasStyle a => a -> a
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightLighter(), x)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lighter)  #288 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def thinWeight(x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #295 (line in Coconut source)
    """
    thinWeight :: HasStyle a => a -> a
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightThin(), x)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thinWeight)  #295 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def ultraLight(x: _coconut_typevar_A_16) -> _coconut_typevar_A_16:  #302 (line in Coconut source)
    """
    ultraLight :: HasStyle a => a -> a
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightUltraLight(), x)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ultraLight)  #302 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def light(x: _coconut_typevar_A_17) -> _coconut_typevar_A_17:  #309 (line in Coconut source)
    """
    light :: HasStyle a => a -> a
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightLight(), x)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(light)  #309 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def mediumWeight(x: _coconut_typevar_A_18) -> _coconut_typevar_A_18:  #316 (line in Coconut source)
    """
    mediumWeight :: HasStyle a => a -> a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightMedium(), x)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mediumWeight)  #316 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def semiBold(x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #323 (line in Coconut source)
    """
    semiBold :: HasStyle a => a -> a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightSemiBold(), x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiBold)  #323 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def ultraBold(x: _coconut_typevar_A_20) -> _coconut_typevar_A_20:  #330 (line in Coconut source)
    """
    ultraBold :: HasStyle a => a -> a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightUltraBold(), x)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ultraBold)  #330 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def heavy(x: _coconut_typevar_A_21) -> _coconut_typevar_A_21:  #337 (line in Coconut source)
    """
    heavy :: HasStyle a => a -> a
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightHeavy(), x)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heavy)  #337 (line in Coconut source)


__all__ = [  #344 (line in Coconut source)
    "Text",  #345 (line in Coconut source)
    "TextAlignment",  #346 (line in Coconut source)
    "BaselineText",  #347 (line in Coconut source)
    "BoxAlignedText",  #348 (line in Coconut source)
    "text",  #349 (line in Coconut source)
    "topLeftText",  #350 (line in Coconut source)
    "alignedText",  #351 (line in Coconut source)
    "baselineText",  #352 (line in Coconut source)
    "mkText",  #353 (line in Coconut source)
    "mkText_",  #354 (line in Coconut source)
    "Font",  #355 (line in Coconut source)
    "_Font",  #356 (line in Coconut source)
    "font",  #357 (line in Coconut source)
    "_font",  #358 (line in Coconut source)
    "FontSize",  #359 (line in Coconut source)
    "_FontSize",  #360 (line in Coconut source)
    "getFontSize",  #361 (line in Coconut source)
    "fontSize",  #362 (line in Coconut source)
    "recommendFontSize",  #363 (line in Coconut source)
    "fontSizeG",  #364 (line in Coconut source)
    "fontSizeN",  #365 (line in Coconut source)
    "fontSizeO",  #366 (line in Coconut source)
    "fontSizeL",  #367 (line in Coconut source)
    "fontSizeM",  #368 (line in Coconut source)
    "_fontSizeR",  #369 (line in Coconut source)
    "_fontSize",  #370 (line in Coconut source)
    "_fontSizeU",  #371 (line in Coconut source)
    "FontSlant",  #372 (line in Coconut source)
    "FontSlantNormal",  #373 (line in Coconut source)
    "FontSlantItalic",  #374 (line in Coconut source)
    "FontSlantOblique",  #375 (line in Coconut source)
    "fontSlant",  #376 (line in Coconut source)
    "_fontSlant",  #377 (line in Coconut source)
    "italic",  #378 (line in Coconut source)
    "oblique",  #379 (line in Coconut source)
    "FontWeight",  #380 (line in Coconut source)
    "FontWeightNormal",  #381 (line in Coconut source)
    "FontWeightBold",  #382 (line in Coconut source)
    "FontWeightBolder",  #383 (line in Coconut source)
    "FontWeightLighter",  #384 (line in Coconut source)
    "FontWeightThin",  #385 (line in Coconut source)
    "FontWeightUltraLight",  #386 (line in Coconut source)
    "FontWeightLight",  #387 (line in Coconut source)
    "FontWeightMedium",  #388 (line in Coconut source)
    "FontWeightSemiBold",  #389 (line in Coconut source)
    "FontWeightUltraBold",  #390 (line in Coconut source)
    "FontWeightHeavy",  #391 (line in Coconut source)
    "fontWeight",  #392 (line in Coconut source)
    "_fontWeight",  #393 (line in Coconut source)
    "bold",  #394 (line in Coconut source)
    "bolder",  #395 (line in Coconut source)
    "lighter",  #396 (line in Coconut source)
    "thinWeight",  #397 (line in Coconut source)
    "ultraLight",  #398 (line in Coconut source)
    "light",  #399 (line in Coconut source)
    "mediumWeight",  #400 (line in Coconut source)
    "semiBold",  #401 (line in Coconut source)
    "ultraBold",  #402 (line in Coconut source)
    "heavy"]  #403 (line in Coconut source)
