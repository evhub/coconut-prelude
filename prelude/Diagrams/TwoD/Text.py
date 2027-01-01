#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8df1846

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.Diagrams.Core.Points import origin  #26 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyAttr  #27 (line in Coconut source)
from prelude.Diagrams.Core.Style import applyMAttr  #27 (line in Coconut source)
from prelude.Diagrams.Core.Style import atAttr  #27 (line in Coconut source)
from prelude.Diagrams.Core.Style import atMAttr  #27 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #28 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  #28 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #28 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  #28 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #29 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #29 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import recommendFillColor  #30 (line in Coconut source)


class _coconut_union_TextAlignment(_coconut.union_base):  #33 (line in Coconut source)
    """
    data TextAlignment n
    -- if the origin is at the start of its baseline, or somewhere in the box
    --  around it, from 0 for the left or the bottom to 1
    """  #38 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BaselineText], _coconut.typing.Type[BoxAlignedText]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextAlignment]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('BaselineText', 'BoxAlignedText')  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TextAlignment = _coconut.class_named(_coconut_py_str('TextAlignment'))(_coconut_union_TextAlignment)  #33 (line in Coconut source)
class BaselineText(_coconut_union_TextAlignment, _coconut.collections.namedtuple("BaselineText", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class BoxAlignedText(_coconut_union_TextAlignment, _coconut.NamedTuple("BoxAlignedText", [("x", 'float'), ("y", 'float')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('x', 'y')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        x: float  #40 (line in Coconut source)
        y: float  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #40 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    TextAlignment: _coconut.typing.TypeAlias = BaselineText | BoxAlignedText  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_TextAlignment.__union_variants__ = (BaselineText, BoxAlignedText)  #33 (line in Coconut source)
    _coconut_union_TextAlignment.__union__ = _coconut_union_TextAlignment  #33 (line in Coconut source)
    TextAlignment = _coconut_union_TextAlignment  #33 (line in Coconut source)

class Text(_coconut.NamedTuple("Text", [("transformation", 'Transformation'), ("alignment", 'TextAlignment'), ("content", 'str')])):  #43 (line in Coconut source)
    """
    data Text n = Text (T2 n) (TextAlignment n) String
    """  #46 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('transformation', 'alignment', 'content')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        transformation: Transformation  #43 (line in Coconut source)
        alignment: TextAlignment  #43 (line in Coconut source)
        content: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (transformation, alignment, content,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    @_coconut_tco  #48 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Text:  #48 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #48 (line in Coconut source)
            # its size is only in its style
            transformation=t.__mappend__(self.transformation).__mappend__(  #50 (line in Coconut source)
                scaling(1 / avgScale(t))))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('transformation', 'alignment', 'content'))  #48 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def mkText(alignment: TextAlignment, s: str) -> QDiagram:  #56 (line in Coconut source)
    """
    mkText :: TextAlignment n -> String -> QDiagram b V2 n Any
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((recommendFillColor))(black,  #60 (line in Coconut source)
        (recommendFontSize)(local(1),  #62 (line in Coconut source)
        mkText_(alignment, s)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkText)  #56 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def mkText_(alignment: TextAlignment, s: str) -> QDiagram:  #67 (line in Coconut source)
    """
    mkText' :: TextAlignment n -> String -> QDiagram b V2 n Any
    -- without a size or a colour
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(Text(identity, alignment, s), pointEnvelope(origin))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkText_)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def text(s: str) -> QDiagram:  #75 (line in Coconut source)
    """
    text :: String -> QDiagram b V2 n Any
    -- with the origin in its middle, 1 high unless there's a fontSize
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(alignedText)(0.5, 0.5, s)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #75 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def topLeftText(s: str) -> QDiagram:  #83 (line in Coconut source)
    """
    topLeftText :: String -> QDiagram b V2 n Any
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(alignedText)(0, 1, s)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topLeftText)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def alignedText(w: float, h: float, s: str) -> QDiagram:  #90 (line in Coconut source)
    """
    alignedText :: n -> n -> String -> QDiagram b V2 n Any
    -- with the origin somewhere from 0 for the left or the bottom to 1
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(mkText)(BoxAlignedText(w, h), s)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignedText)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def baselineText(s: str) -> QDiagram:  #98 (line in Coconut source)
    """
    baselineText :: String -> QDiagram b V2 n Any
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(mkText)(BaselineText(), s)  #102 (line in Coconut source)


# fonts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baselineText)  #98 (line in Coconut source)


class Font(_coconut.NamedTuple("Font", [("getFont", 'str')]), Innermost):  #108 (line in Coconut source)
    """
    newtype Font = Font (Last String)
    """  #111 (line in Coconut source)


    #: _Font :: Iso' Font String
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('getFont',)  #108 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        getFont: str  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFont,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #108 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #108 (line in Coconut source)
        __iter_getitem__ = None  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFont',))  #108 (line in Coconut source)

_Font = iso(((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), Font)  #115 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def font(name: str, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #118 (line in Coconut source)
    """
    font :: HasStyle a => String -> a -> a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(Font(name), x)  #122 (line in Coconut source)


#: _font :: Lens' (Style v n) (Maybe String)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(font)  #118 (line in Coconut source)


_font = _coconut_forward_compose(mapping(_Font), atAttr(Font))  #126 (line in Coconut source)


# sizes:


class FontSize(_coconut.NamedTuple("FontSize", [("size", 'Recommend_[float]')])):  #132 (line in Coconut source)
    """
    newtype FontSize n = FontSize (Recommend (Last n))
    """  #135 (line in Coconut source)

    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('size',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        size: Recommend_[float]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

    def __mappend__(self, other: FontSize) -> FontSize:  #137 (line in Coconut source)
        return (self  #138 (line in Coconut source)
            if (isinstance)(self.size, Commit) and (isinstance)(other.size, Recommend)  #139 (line in Coconut source)
            else other)  #140 (line in Coconut source)


    #: _FontSize :: Iso' (FontSize n) (Recommend n)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #137 (line in Coconut source)

_FontSize = iso(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), FontSize)  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def getFontSize(size: FontSize) -> float:  #148 (line in Coconut source)
    """
    getFontSize :: FontSize n -> n
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(getRecommend)(size.size)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFontSize)  #148 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def fontSize(size: Measure, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #155 (line in Coconut source)
    """
    fontSize :: HasStyle a => Measure n -> a -> a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size.__fmap__(lambda n: FontSize(Commit(n))), x)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSize)  #155 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def recommendFontSize(size: Measure, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #162 (line in Coconut source)
    """
    recommendFontSize :: HasStyle a => Measure n -> a -> a
    -- which any other size takes the place of
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size.__fmap__(lambda n: FontSize(Recommend(n))), x)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recommendFontSize)  #162 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def fontSizeG(size: float, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #170 (line in Coconut source)
    """
    fontSizeG :: HasStyle a => n -> a -> a
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(globalM(size), x)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeG)  #170 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def fontSizeN(size: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #177 (line in Coconut source)
    """
    fontSizeN :: HasStyle a => n -> a -> a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(normalized(size), x)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeN)  #177 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def fontSizeO(size: float, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #184 (line in Coconut source)
    """
    fontSizeO :: HasStyle a => n -> a -> a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(output(size), x)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeO)  #184 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def fontSizeL(size: float, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #191 (line in Coconut source)
    """
    fontSizeL :: HasStyle a => n -> a -> a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(fontSize)(local(size), x)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeL)  #191 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def fontSizeM(size: Measured[FontSize], x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #198 (line in Coconut source)
    """
    fontSizeM :: HasStyle a => FontSizeM n -> a -> a
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(applyMAttr)(FontSize, size, x)  #202 (line in Coconut source)


#: _fontSizeR :: Lens' (Style v n) (Measured n (Recommend n))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSizeM)  #198 (line in Coconut source)


_fontSizeR = (  #206 (line in Coconut source)
    _coconut_forward_compose(anon(local(1).__fmap__(Recommend), lambda _: False),  #209 (line in Coconut source)
    mapping(mapping(_FontSize)),  #208 (line in Coconut source)
    atMAttr(FontSize)))  #207 (line in Coconut source)

#: _fontSize :: Lens' (Style v n) (Measure n)
_fontSize = _coconut_forward_compose(mapping(iso(getRecommend, Commit)), _fontSizeR)  #213 (line in Coconut source)

#: _fontSizeU :: Lens' (Style v n) (Maybe n)
_fontSizeU = _coconut_forward_compose(mapping(iso(getRecommend, Commit)), mapping(_FontSize), atAttr(FontSize))  #216 (line in Coconut source)


# slants and weights:


class _coconut_union_FontSlant(_coconut.union_base):  #222 (line in Coconut source)
    """
    data FontSlant
    """  #225 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FontSlantNormal], _coconut.typing.Type[FontSlantItalic], _coconut.typing.Type[FontSlantOblique]], ...]]'  #222 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FontSlant]]'  #222 (line in Coconut source)
    else:  #222 (line in Coconut source)
        _coconut_union_variants = ('FontSlantNormal', 'FontSlantItalic', 'FontSlantOblique')  #222 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FontSlant = _coconut.class_named(_coconut_py_str('FontSlant'))(_coconut_union_FontSlant)  #222 (line in Coconut source)
class FontSlantNormal(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantNormal", ()), _coconut.union_variant):  #226 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ()  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)

class FontSlantItalic(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantItalic", ()), _coconut.union_variant):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ()  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

class FontSlantOblique(_coconut_union_FontSlant, _coconut.collections.namedtuple("FontSlantOblique", ()), _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ()  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)



if TYPE_CHECKING:  #222 (line in Coconut source)
    FontSlant: _coconut.typing.TypeAlias = FontSlantNormal | FontSlantItalic | FontSlantOblique  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _coconut_union_FontSlant.__union_variants__ = (FontSlantNormal, FontSlantItalic, FontSlantOblique)  #222 (line in Coconut source)
    _coconut_union_FontSlant.__union__ = _coconut_union_FontSlant  #222 (line in Coconut source)
    FontSlant = _coconut_union_FontSlant  #222 (line in Coconut source)

class _Slant(_coconut.NamedTuple("_Slant", [("slant", 'FontSlant')]), Innermost):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('slant',)  #231 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #231 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #231 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        slant: FontSlant  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slant,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #231 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #231 (line in Coconut source)
        __iter_getitem__ = None  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slant',))  #231 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def fontSlant(slant: FontSlant, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #234 (line in Coconut source)
    """
    fontSlant :: HasStyle a => FontSlant -> a -> a
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Slant(slant), x)  #238 (line in Coconut source)


#: _fontSlant :: Lens' (Style v n) FontSlant
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontSlant)  #234 (line in Coconut source)


_fontSlant = _coconut_forward_compose(non(FontSlantNormal()), mapping(iso(((lambda _coconut_obj: _coconut_obj.slant) if TYPE_CHECKING else _coconut.operator.attrgetter("slant")), _Slant)), atAttr(_Slant))  #242 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def italic(x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #245 (line in Coconut source)
    """
    italic :: HasStyle a => a -> a
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(fontSlant)(FontSlantItalic(), x)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(italic)  #245 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def oblique(x: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #252 (line in Coconut source)
    """
    oblique :: HasStyle a => a -> a
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(fontSlant)(FontSlantOblique(), x)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oblique)  #252 (line in Coconut source)


class _coconut_union_FontWeight(_coconut.union_base):  #259 (line in Coconut source)
    """
    data FontWeight
    """  #262 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FontWeightNormal], _coconut.typing.Type[FontWeightBold], _coconut.typing.Type[FontWeightBolder], _coconut.typing.Type[FontWeightLighter], _coconut.typing.Type[FontWeightThin], _coconut.typing.Type[FontWeightUltraLight], _coconut.typing.Type[FontWeightLight], _coconut.typing.Type[FontWeightMedium], _coconut.typing.Type[FontWeightSemiBold], _coconut.typing.Type[FontWeightUltraBold], _coconut.typing.Type[FontWeightHeavy]], ...]]'  #259 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FontWeight]]'  #259 (line in Coconut source)
    else:  #259 (line in Coconut source)
        _coconut_union_variants = ('FontWeightNormal', 'FontWeightBold', 'FontWeightBolder', 'FontWeightLighter', 'FontWeightThin', 'FontWeightUltraLight', 'FontWeightLight', 'FontWeightMedium', 'FontWeightSemiBold', 'FontWeightUltraBold', 'FontWeightHeavy')  #259 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FontWeight = _coconut.class_named(_coconut_py_str('FontWeight'))(_coconut_union_FontWeight)  #259 (line in Coconut source)
class FontWeightNormal(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightNormal", ()), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ()  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)

class FontWeightBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightBold", ()), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ()  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)

class FontWeightBolder(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightBolder", ()), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ()  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)

class FontWeightLighter(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightLighter", ()), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ()  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

class FontWeightThin(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightThin", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class FontWeightUltraLight(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightUltraLight", ()), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ()  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)

class FontWeightLight(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightLight", ()), _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ()  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)

class FontWeightMedium(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightMedium", ()), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ()  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)

class FontWeightSemiBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightSemiBold", ()), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ()  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

class FontWeightUltraBold(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightUltraBold", ()), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ()  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

class FontWeightHeavy(_coconut_union_FontWeight, _coconut.collections.namedtuple("FontWeightHeavy", ()), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ()  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)



if TYPE_CHECKING:  #259 (line in Coconut source)
    FontWeight: _coconut.typing.TypeAlias = FontWeightNormal | FontWeightBold | FontWeightBolder | FontWeightLighter | FontWeightThin | FontWeightUltraLight | FontWeightLight | FontWeightMedium | FontWeightSemiBold | FontWeightUltraBold | FontWeightHeavy  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    _coconut_union_FontWeight.__union_variants__ = (FontWeightNormal, FontWeightBold, FontWeightBolder, FontWeightLighter, FontWeightThin, FontWeightUltraLight, FontWeightLight, FontWeightMedium, FontWeightSemiBold, FontWeightUltraBold, FontWeightHeavy)  #259 (line in Coconut source)
    _coconut_union_FontWeight.__union__ = _coconut_union_FontWeight  #259 (line in Coconut source)
    FontWeight = _coconut_union_FontWeight  #259 (line in Coconut source)

class _Weight(_coconut.NamedTuple("_Weight", [("weight", 'FontWeight')]), Innermost):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('weight',)  #276 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #276 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #276 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        weight: FontWeight  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weight,) = _coconut.data_field_getters(1)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #276 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #276 (line in Coconut source)
        __iter_getitem__ = None  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weight',))  #276 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def fontWeight(weight: FontWeight, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #279 (line in Coconut source)
    """
    fontWeight :: HasStyle a => FontWeight -> a -> a
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(applyAttr)(_Weight(weight), x)  #283 (line in Coconut source)


#: _fontWeight :: Lens' (Style v n) FontWeight
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontWeight)  #279 (line in Coconut source)


_fontWeight = (  #287 (line in Coconut source)
    _coconut_forward_compose(non(FontWeightNormal()), mapping(iso(((lambda _coconut_obj: _coconut_obj.weight) if TYPE_CHECKING else _coconut.operator.attrgetter("weight")), _Weight)), atAttr(_Weight)))  #288 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def bold(x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #292 (line in Coconut source)
    """
    bold :: HasStyle a => a -> a
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightBold(), x)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bold)  #292 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def bolder(x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #299 (line in Coconut source)
    """
    bolder :: HasStyle a => a -> a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightBolder(), x)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bolder)  #299 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def lighter(x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #306 (line in Coconut source)
    """
    lighter :: HasStyle a => a -> a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightLighter(), x)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lighter)  #306 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def thinWeight(x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #313 (line in Coconut source)
    """
    thinWeight :: HasStyle a => a -> a
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightThin(), x)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thinWeight)  #313 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def ultraLight(x: _coconut_typevar_A_16) -> _coconut_typevar_A_16:  #320 (line in Coconut source)
    """
    ultraLight :: HasStyle a => a -> a
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightUltraLight(), x)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ultraLight)  #320 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def light(x: _coconut_typevar_A_17) -> _coconut_typevar_A_17:  #327 (line in Coconut source)
    """
    light :: HasStyle a => a -> a
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightLight(), x)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(light)  #327 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def mediumWeight(x: _coconut_typevar_A_18) -> _coconut_typevar_A_18:  #334 (line in Coconut source)
    """
    mediumWeight :: HasStyle a => a -> a
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightMedium(), x)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mediumWeight)  #334 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def semiBold(x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #341 (line in Coconut source)
    """
    semiBold :: HasStyle a => a -> a
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightSemiBold(), x)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiBold)  #341 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def ultraBold(x: _coconut_typevar_A_20) -> _coconut_typevar_A_20:  #348 (line in Coconut source)
    """
    ultraBold :: HasStyle a => a -> a
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightUltraBold(), x)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ultraBold)  #348 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def heavy(x: _coconut_typevar_A_21) -> _coconut_typevar_A_21:  #355 (line in Coconut source)
    """
    heavy :: HasStyle a => a -> a
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(fontWeight)(FontWeightHeavy(), x)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heavy)  #355 (line in Coconut source)


__all__ = [  #362 (line in Coconut source)
    "Text",  #363 (line in Coconut source)
    "TextAlignment",  #364 (line in Coconut source)
    "BaselineText",  #365 (line in Coconut source)
    "BoxAlignedText",  #366 (line in Coconut source)
    "text",  #367 (line in Coconut source)
    "topLeftText",  #368 (line in Coconut source)
    "alignedText",  #369 (line in Coconut source)
    "baselineText",  #370 (line in Coconut source)
    "mkText",  #371 (line in Coconut source)
    "mkText_",  #372 (line in Coconut source)
    "Font",  #373 (line in Coconut source)
    "_Font",  #374 (line in Coconut source)
    "font",  #375 (line in Coconut source)
    "_font",  #376 (line in Coconut source)
    "FontSize",  #377 (line in Coconut source)
    "_FontSize",  #378 (line in Coconut source)
    "getFontSize",  #379 (line in Coconut source)
    "fontSize",  #380 (line in Coconut source)
    "recommendFontSize",  #381 (line in Coconut source)
    "fontSizeG",  #382 (line in Coconut source)
    "fontSizeN",  #383 (line in Coconut source)
    "fontSizeO",  #384 (line in Coconut source)
    "fontSizeL",  #385 (line in Coconut source)
    "fontSizeM",  #386 (line in Coconut source)
    "_fontSizeR",  #387 (line in Coconut source)
    "_fontSize",  #388 (line in Coconut source)
    "_fontSizeU",  #389 (line in Coconut source)
    "FontSlant",  #390 (line in Coconut source)
    "FontSlantNormal",  #391 (line in Coconut source)
    "FontSlantItalic",  #392 (line in Coconut source)
    "FontSlantOblique",  #393 (line in Coconut source)
    "fontSlant",  #394 (line in Coconut source)
    "_fontSlant",  #395 (line in Coconut source)
    "italic",  #396 (line in Coconut source)
    "oblique",  #397 (line in Coconut source)
    "FontWeight",  #398 (line in Coconut source)
    "FontWeightNormal",  #399 (line in Coconut source)
    "FontWeightBold",  #400 (line in Coconut source)
    "FontWeightBolder",  #401 (line in Coconut source)
    "FontWeightLighter",  #402 (line in Coconut source)
    "FontWeightThin",  #403 (line in Coconut source)
    "FontWeightUltraLight",  #404 (line in Coconut source)
    "FontWeightLight",  #405 (line in Coconut source)
    "FontWeightMedium",  #406 (line in Coconut source)
    "FontWeightSemiBold",  #407 (line in Coconut source)
    "FontWeightUltraBold",  #408 (line in Coconut source)
    "FontWeightHeavy",  #409 (line in Coconut source)
    "fontWeight",  #410 (line in Coconut source)
    "_fontWeight",  #411 (line in Coconut source)
    "bold",  #412 (line in Coconut source)
    "bolder",  #413 (line in Coconut source)
    "lighter",  #414 (line in Coconut source)
    "thinWeight",  #415 (line in Coconut source)
    "ultraLight",  #416 (line in Coconut source)
    "light",  #417 (line in Coconut source)
    "mediumWeight",  #418 (line in Coconut source)
    "semiBold",  #419 (line in Coconut source)
    "ultraBold",  #420 (line in Coconut source)
    "heavy"]  #421 (line in Coconut source)
