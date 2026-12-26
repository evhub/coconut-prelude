#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a3367e5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Backend/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Backend.Types (the Chart package): the styles that
charts are drawn with.

    LineStyle(width=2, color=blue, dashes=(5, 3))
    FontStyle(size=15, weight=FontWeightBold())

A record's field has a lens with the name it has in Haskell, such as
line_width. The caps, joins, slants, and weights are those of the diagrams
package, and a color can be a Colour, without opaque.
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




from prelude.Control.Lens.Type import Lens  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #15 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #16 (line in Coconut source)
from prelude.Data.Colour import black  #16 (line in Coconut source)
from prelude.Data.Colour.Names import white  #17 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCap  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapButt  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapRound  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapSquare  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoin  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinBevel  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinMiter  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinRound  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlant  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantItalic  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantNormal  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantOblique  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeight  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBold  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightNormal  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #37 (line in Coconut source)


class LineStyle(_coconut.NamedTuple("LineStyle", [("width", 'float'), ("color", 'AnyColour'), ("dashes", '_coconut.typing.Sequence[float]'), ("cap", 'LineCap'), ("join", 'LineJoin')])):  #40 (line in Coconut source)
    """
    data LineStyle = LineStyle {_line_width, _line_color, _line_dashes, _line_cap, _line_join}
    """  #49 (line in Coconut source)


    #: line_width :: Lens' LineStyle Double
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('width', 'color', 'dashes', 'cap', 'join')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        width: float  #40 (line in Coconut source)
        color: AnyColour  #40 (line in Coconut source)
        dashes: _coconut.typing.Sequence[float]  #40 (line in Coconut source)
        cap: LineCap  #40 (line in Coconut source)
        join: LineJoin  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, color, dashes, cap, join,) = _coconut.data_field_getters(5)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        width: float=1.0,  #41 (line in Coconut source)
        color: AnyColour=black,  #42 (line in Coconut source)
        dashes: _coconut.typing.Sequence[float]=(),  #43 (line in Coconut source)
        cap: LineCap=LineCapButt(),  #44 (line in Coconut source)
        join: LineJoin=LineJoinBevel()):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (width, color, dashes, cap, join))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #40 (line in Coconut source)
        _field_defaults = {"width": __new__.__defaults__[0], "color": __new__.__defaults__[1], "dashes": __new__.__defaults__[2], "cap": __new__.__defaults__[3], "join": __new__.__defaults__[4]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'color', 'dashes', 'cap', 'join'))  #40 (line in Coconut source)

line_width: Lens = field("width")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
#: line_color :: Lens' LineStyle (AlphaColour Double)
line_color: Lens = field("color")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
#: line_dashes :: Lens' LineStyle [Double]
line_dashes: Lens = field("dashes")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
#: line_cap :: Lens' LineStyle LineCap
line_cap: Lens = field("cap")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
#: line_join :: Lens' LineStyle LineJoin
line_join: Lens = field("join")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


class FontStyle(_coconut.NamedTuple("FontStyle", [("name", 'str'), ("size", 'float'), ("slant", 'FontSlant'), ("weight", 'FontWeight'), ("color", 'AnyColour')])):  #64 (line in Coconut source)
    """
    data FontStyle = FontStyle {_font_name, _font_size, _font_slant, _font_weight, _font_color}
    """  #73 (line in Coconut source)


    #: font_name :: Lens' FontStyle String
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name', 'size', 'slant', 'weight', 'color')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: str  #64 (line in Coconut source)
        size: float  #64 (line in Coconut source)
        slant: FontSlant  #64 (line in Coconut source)
        weight: FontWeight  #64 (line in Coconut source)
        color: AnyColour  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, size, slant, weight, color,) = _coconut.data_field_getters(5)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    def __new__(cls,  #64 (line in Coconut source)
        name: str="sans-serif",  #65 (line in Coconut source)
        size: float=10.0,  #66 (line in Coconut source)
        slant: FontSlant=FontSlantNormal(),  #67 (line in Coconut source)
        weight: FontWeight=FontWeightNormal(),  #68 (line in Coconut source)
        color: AnyColour=black):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, size, slant, weight, color))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #64 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "size": __new__.__defaults__[1], "slant": __new__.__defaults__[2], "weight": __new__.__defaults__[3], "color": __new__.__defaults__[4]}  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'size', 'slant', 'weight', 'color'))  #64 (line in Coconut source)

font_name: Lens = field("name")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
#: font_size :: Lens' FontStyle Double
font_size: Lens = field("size")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
#: font_slant :: Lens' FontStyle FontSlant
font_slant: Lens = field("slant")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
#: font_weight :: Lens' FontStyle FontWeight
font_weight: Lens = field("weight")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
#: font_color :: Lens' FontStyle (AlphaColour Double)
font_color: Lens = field("color")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


class _coconut_union_HTextAnchor(_coconut.union_base):  #88 (line in Coconut source)
    """
    data HTextAnchor = HTA_Left | HTA_Centre | HTA_Right
    """  #91 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HTA_Left], _coconut.typing.Type[HTA_Centre], _coconut.typing.Type[HTA_Right]], ...]]'  #88 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HTextAnchor]]'  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        _coconut_union_variants = ('HTA_Left', 'HTA_Centre', 'HTA_Right')  #88 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HTextAnchor = _coconut.class_named(_coconut_py_str('HTextAnchor'))(_coconut_union_HTextAnchor)  #88 (line in Coconut source)
class HTA_Left(_coconut_union_HTextAnchor, _coconut.collections.namedtuple("HTA_Left", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class HTA_Centre(_coconut_union_HTextAnchor, _coconut.collections.namedtuple("HTA_Centre", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class HTA_Right(_coconut_union_HTextAnchor, _coconut.collections.namedtuple("HTA_Right", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)



if TYPE_CHECKING:  #88 (line in Coconut source)
    HTextAnchor = HTA_Left | HTA_Centre | HTA_Right  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _coconut_union_HTextAnchor.__union_variants__ = (HTA_Left, HTA_Centre, HTA_Right)  #88 (line in Coconut source)
    _coconut_union_HTextAnchor.__union__ = _coconut_union_HTextAnchor  #88 (line in Coconut source)
    HTextAnchor = _coconut_union_HTextAnchor  #88 (line in Coconut source)

class _coconut_union_VTextAnchor(_coconut.union_base):  #97 (line in Coconut source)
    """
    data VTextAnchor = VTA_Top | VTA_Centre | VTA_Bottom | VTA_BaseLine
    """  #100 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VTA_Top], _coconut.typing.Type[VTA_Centre], _coconut.typing.Type[VTA_Bottom], _coconut.typing.Type[VTA_BaseLine]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VTextAnchor]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('VTA_Top', 'VTA_Centre', 'VTA_Bottom', 'VTA_BaseLine')  #97 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VTextAnchor = _coconut.class_named(_coconut_py_str('VTextAnchor'))(_coconut_union_VTextAnchor)  #97 (line in Coconut source)
class VTA_Top(_coconut_union_VTextAnchor, _coconut.collections.namedtuple("VTA_Top", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

class VTA_Centre(_coconut_union_VTextAnchor, _coconut.collections.namedtuple("VTA_Centre", ()), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

class VTA_Bottom(_coconut_union_VTextAnchor, _coconut.collections.namedtuple("VTA_Bottom", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class VTA_BaseLine(_coconut_union_VTextAnchor, _coconut.collections.namedtuple("VTA_BaseLine", ()), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    VTextAnchor = VTA_Top | VTA_Centre | VTA_Bottom | VTA_BaseLine  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_VTextAnchor.__union_variants__ = (VTA_Top, VTA_Centre, VTA_Bottom, VTA_BaseLine)  #97 (line in Coconut source)
    _coconut_union_VTextAnchor.__union__ = _coconut_union_VTextAnchor  #97 (line in Coconut source)
    VTextAnchor = _coconut_union_VTextAnchor  #97 (line in Coconut source)

class TextSize(_coconut.NamedTuple("TextSize", [("textSizeWidth", 'float'), ("textSizeAscent", 'float'), ("textSizeDescent", 'float'), ("textSizeYBearing", 'float'), ("textSizeHeight", 'float')])):  #107 (line in Coconut source)
    """
    data TextSize = TextSize {textSizeWidth, textSizeAscent, textSizeDescent, textSizeYBearing, textSizeHeight :: Double}
    -- where the bearing is how tall a capital letter is
    """  #117 (line in Coconut source)


    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('textSizeWidth', 'textSizeAscent', 'textSizeDescent', 'textSizeYBearing', 'textSizeHeight')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        textSizeWidth: float  #107 (line in Coconut source)
        textSizeAscent: float  #107 (line in Coconut source)
        textSizeDescent: float  #107 (line in Coconut source)
        textSizeYBearing: float  #107 (line in Coconut source)
        textSizeHeight: float  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textSizeWidth, textSizeAscent, textSizeDescent, textSizeYBearing, textSizeHeight,) = _coconut.data_field_getters(5)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textSizeWidth', 'textSizeAscent', 'textSizeDescent', 'textSizeYBearing', 'textSizeHeight'))  #107 (line in Coconut source)

class FillStyle(_coconut.NamedTuple("FillStyle", [("color", 'AnyColour')])):  #120 (line in Coconut source)
    """
    newtype FillStyle = FillStyleSolid {_fill_color :: AlphaColour Double}
    """  #123 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('color',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        color: AnyColour  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    def __new__(cls, color: AnyColour=white):  #120 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (color,))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #120 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0]}  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #120 (line in Coconut source)

def FillStyleSolid(color: AnyColour) -> FillStyle:  #126 (line in Coconut source)
    """
    FillStyleSolid :: AlphaColour Double -> FillStyle
    """  #129 (line in Coconut source)
    return FillStyle(color)  #130 (line in Coconut source)


#: fill_color :: Lens' FillStyle (AlphaColour Double)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(FillStyleSolid)  #126 (line in Coconut source)


fill_color: Lens = field("color")  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


class AlignmentFns(_coconut.NamedTuple("AlignmentFns", [("afPointAlignFn", '_coconut.typing.Callable[[Point], Point]'), ("afCoordAlignFn", '_coconut.typing.Callable[[Point], Point]')])):  #137 (line in Coconut source)
    """
    data AlignmentFns = AlignmentFns {afPointAlignFn, afCoordAlignFn :: Point -> Point}
    -- how to move points so that lines (or the edges of what's filled) are
    --  exactly on pixels
    """  #142 (line in Coconut source)


    #: bitmapAlignmentFns :: AlignmentFns
    #: -- for pictures made of pixels
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('afPointAlignFn', 'afCoordAlignFn')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        afPointAlignFn: _coconut.typing.Callable[[Point], Point]  #137 (line in Coconut source)
        afCoordAlignFn: _coconut.typing.Callable[[Point], Point]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (afPointAlignFn, afCoordAlignFn,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('afPointAlignFn', 'afCoordAlignFn'))  #137 (line in Coconut source)

bitmapAlignmentFns: AlignmentFns = AlignmentFns(  #147 (line in Coconut source)
    lambda p: Point(round(p.x - 0.5) + 0.5, round(p.y - 0.5) + 0.5),  #148 (line in Coconut source)
    lambda p: Point(float(round(p.x)), float(round(p.y))))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

#: vectorAlignmentFns :: AlignmentFns
#: -- leaves points where they are
vectorAlignmentFns: AlignmentFns = AlignmentFns(ident, ident)  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "LineStyle",  #158 (line in Coconut source)
    "line_width",  #159 (line in Coconut source)
    "line_color",  #160 (line in Coconut source)
    "line_dashes",  #161 (line in Coconut source)
    "line_cap",  #162 (line in Coconut source)
    "line_join",  #163 (line in Coconut source)
    "FontStyle",  #164 (line in Coconut source)
    "font_name",  #165 (line in Coconut source)
    "font_size",  #166 (line in Coconut source)
    "font_slant",  #167 (line in Coconut source)
    "font_weight",  #168 (line in Coconut source)
    "font_color",  #169 (line in Coconut source)
    "HTextAnchor",  #170 (line in Coconut source)
    "HTA_Left",  #171 (line in Coconut source)
    "HTA_Centre",  #172 (line in Coconut source)
    "HTA_Right",  #173 (line in Coconut source)
    "VTextAnchor",  #174 (line in Coconut source)
    "VTA_Top",  #175 (line in Coconut source)
    "VTA_Centre",  #176 (line in Coconut source)
    "VTA_Bottom",  #177 (line in Coconut source)
    "VTA_BaseLine",  #178 (line in Coconut source)
    "TextSize",  #179 (line in Coconut source)
    "FillStyle",  #180 (line in Coconut source)
    "FillStyleSolid",  #181 (line in Coconut source)
    "fill_color",  #182 (line in Coconut source)
    "AlignmentFns",  #183 (line in Coconut source)
    "bitmapAlignmentFns",  #184 (line in Coconut source)
    "vectorAlignmentFns"]  #185 (line in Coconut source)
